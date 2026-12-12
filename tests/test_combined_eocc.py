"""A real Pi process resets against a local synthetic model and task relay."""

import base64
import json
import os
import re
import threading
import time
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from unittest.mock import patch

import harness


MODEL = "zai-org/glm-5.2-maas"
BRIEF = "Respect the issued dimensions and pressure."


def tool(name, **arguments):
  return {"tool_calls": [{
      "index": 0, "id": f"fixture_{name}", "type": "function",
      "function": {"name": name, "arguments": json.dumps(arguments)},
  }]}


def recap(action):
  return {"content": json.dumps({
      "requirements": [], "sources": [], "deliverables": [], "checks": [],
      "open_issues": [], "dead_ends": [], "reopen": [], "done_when": "Deliverable is saved",
      "next_action": action,
  })}


class SyntheticModel(BaseHTTPRequestHandler):
  def log_message(self, *_args):
    pass

  def do_POST(self):
    request = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
    self.server.requests.append(request)
    if not self.server.replies:
      self.send_error(400, "Unexpected synthetic request")
      return
    delta, input_tokens = self.server.replies.pop(0)
    if callable(delta):
      delta = delta(request)
    finish = "tool_calls" if "tool_calls" in delta else "stop"
    header = {"id": "fixture", "object": "chat.completion.chunk", "created": 1, "model": MODEL}
    chunks = [
        {**header, "choices": [{"index": 0, "delta": {"role": "assistant", **delta}, "finish_reason": None}]},
        {**header, "choices": [{"index": 0, "delta": {}, "finish_reason": finish}]},
        {**header, "choices": [], "usage": {
            "prompt_tokens": input_tokens, "completion_tokens": 42, "total_tokens": input_tokens + 42,
        }},
    ]
    body = ("".join(f"data: {json.dumps(chunk)}\n\n" for chunk in chunks) + "data: [DONE]\n\n").encode()
    self.send_response(200)
    self.send_header("Content-Type", "text/event-stream")
    self.send_header("Content-Length", str(len(body)))
    self.end_headers()
    self.wfile.write(body)


class TaskFiles:
  workdir = "/app"
  instruction = BRIEF
  mcp_servers = []

  def __init__(self):
    self.deadline = time.monotonic() + 240
    self.files, self.logs, self.usage_calls = {}, [], []
    self.final_message = ""

  def time_left(self):
    return self.deadline - time.monotonic()

  async def exec(self, command, timeout_sec=120):
    if "find -P" not in command:
      raise AssertionError("Unexpected synthetic command")
    return {"output": "/app/schedule.xlsx\0/app/capacity.pdf\0/app/reference.txt\0", "exit_code": 0}

  async def read_result(self, path):
    if path != "/app/reference.txt":
      raise AssertionError("Unexpected reference read")
    source = b"Revision B governs the east wing. The issued pressure limit is 25 kPa."
    return {"ok": True, "content_b64": base64.b64encode(source).decode(), "size": len(source)}

  async def log(self, message):
    self.logs.append(message)

  async def usage(self, model, **counts):
    self.usage_calls.append(counts)

  async def write_file(self, path, data, append):
    self.files[path] = (self.files.get(path, b"") + data) if append else data
    return len(data)


@unittest.skipUnless(os.name == "posix", "Pi subprocess lifecycle uses POSIX process groups")
class CombinedEoccTest(unittest.IsolatedAsyncioTestCase):
  async def test_investigation_survives_real_eocc_reset_and_can_be_recorded(self):
    schedule, capacity = "/app/schedule.xlsx", "/app/capacity.pdf"
    model = ThreadingHTTPServer(("127.0.0.1", 0), SyntheticModel)
    self.addCleanup(model.server_close)
    model.requests = []

    def record_restored_investigation(request):
      match = re.search(r"ref-[0-9a-f-]{36}", json.dumps(request["messages"][-1]))
      if not match:
        raise AssertionError("Dependency map did not restore the saved investigation")
      return tool("record_findings", investigation_id=match.group(0), tier=2)

    model.replies = [
        (tool("path_checkpoint", action="record_intake",
              sources=[{"path": schedule, "contents": "Issued schedule"}, {"path": capacity, "contents": "Pressure limit"}],
              requirements=[{"requirement": "Use issued dimensions", "source": schedule},
                            {"requirement": "Respect pressure limit", "source": capacity}],
              outputs=[{"target": "report.txt", "expectation": "One checked row"}]), 2_000),
        (tool("dependency_map", action="record", nodes=[{
            "id": "schedule", "path": schedule, "location": "sheet 1",
            "status": "understood", "tier": 2, "evidence": "Issued dimensions",
        }]), 96_000),
        (recap("Read the checklist and inspect the map"), 97_000),
        (tool("path_checkpoint", action="read", doc="requirements"), 2_000),
        (tool("dependency_map", action="inspect"), 2_200),
        (tool("write", path="/app/must-stay-blocked.txt", content="Should not be written"), 2_250),
        (tool("path_checkpoint", action="update_requirement", requirement_id="R1",
              status="written", deliverable="report.txt", evidence="Dimension row is drafted"), 2_300),
        (tool("dependency_map", action="record", nodes=[{
            "id": "capacity", "path": capacity, "location": "p. 2", "status": "needs_reference",
            "question": "Which edition governs pressure?", "affectedOutputs": ["report.txt"],
        }]), 2_500),
        (tool("investigate_reference", node_id="capacity", candidates=[{"path": "/app/reference.txt"}]), 96_000),
        ({"content": json.dumps({
            "status": "resolved", "candidate": 1, "location": "line 1", "scope": "east wing",
            "revision": "B", "evidence": "issued pressure limit is 25 kPa",
            "finding": "Revision B governs pressure at 25 kPa",
        })}, 1_200),
        (recap("Reopen the state before writing"), 97_000),
        (tool("path_checkpoint", action="read", doc="requirements"), 2_000),
        (tool("dependency_map", action="inspect"), 2_200),
        (record_restored_investigation, 2_300),
        (tool("write", path="/app/report.txt", content="Revision B: 25 kPa"), 2_400),
        ({"content": "Saved report.txt with the issued limit."}, 2_600),
    ]
    thread = threading.Thread(target=model.serve_forever)
    thread.start()
    self.addCleanup(thread.join, 2)
    self.addCleanup(model.shutdown)
    session = TaskFiles()
    with patch.dict(os.environ, {
        "PATH_EOCC_128K": "1",
        "MODEL_NAME": MODEL,
        "MODEL_BASE_URL": f"http://127.0.0.1:{model.server_port}/v1",
        "MODEL_API_KEY": "synthetic-key",
        "PATH": os.environ["PATH"],
    }, clear=True), patch.object(harness, "PI", str(harness.HERE / "node_modules/.bin/pi")):
      final = await harness.solve(session)
    self.assertFalse(model.replies, session.logs)
    self.assertEqual(final, "Saved report.txt with the issued limit.")
    self.assertEqual(session.files, {"/app/report.txt": b"Revision B: 25 kPa"})
    self.assertEqual(sum("EoCC resuming" in log for log in session.logs), 2)
    self.assertEqual(len(model.requests), len(session.usage_calls))
    for turn in (3, 11):
      self.assertEqual([m["role"] for m in model.requests[turn]["messages"]], ["system", "user"])
      self.assertEqual(model.requests[turn]["messages"][0], model.requests[0]["messages"][0])
    investigation = model.requests[9]
    self.assertEqual([m["role"] for m in investigation["messages"]], ["system", "user"])
    self.assertNotIn("tools", investigation)
    self.assertNotIn(BRIEF, json.dumps(investigation["messages"]))
    self.assertIn("issued pressure limit is 25 kPa", json.dumps(investigation["messages"]))
    self.assertTrue(any("EXP 4 investigation stop=stop input=1200" in log for log in session.logs))
    self.assertIn(capacity, json.dumps(model.requests[5]["messages"][-1]))
    self.assertIn("Which edition governs pressure?", json.dumps(model.requests[13]["messages"][-1]))
    self.assertIn('\"status\":\"written\"', str(model.requests[12]["messages"][-1]))
    self.assertIn("report.txt", json.dumps(model.requests[14]["messages"][-1]))
