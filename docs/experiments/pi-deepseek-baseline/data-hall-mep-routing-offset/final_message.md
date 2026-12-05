Only 8 clashes, all benign:
1. CHW branches overlapping each other — my AABB treats cylinders conservatively; branches are parallel at different X so shouldn't overlap. But my `cylinder` axis=Y rotation puts them centered at each cx... AABB in X is cx±radius, so different cx (1800 apart) → shouldn't overlap. Unless the axis=Y rotation matrix is wrong, making them span X. Let me check the placement math for axis="Y". 

For axis Y, I want circle in XZ plane sweeping +Y. Default profile circle is in XY plane (extrude +Z). To extrude along +Y: rotate so local Z→global Y. My matrix sets columns: e_x'=(0,?, -1)... Let me verify: I set m[0,0]=0,m[0,2]=1, m[2,0]=-1,m[2,2]=0, m[1,1]=1. So rotation R columns:
- col0 (image of local x) = (m00,m10,m20)=(0,0,-1)
- col1 = (0,1,0)
- col2 = (1,0,0)
det = ? It's a permutation; det = +1? This maps local z→(1,0,0)=X. That's axis X not Y. Bug. For axis Y I need local z→+Y. Let me just build rotation properly using a helper.

2. TelecomDrop-076/087 clipping tray — drop z-range top vs tray. Drop height = TRAY_Z - TRAY_H/2 - RACK_H, centered at ((RACK_H + TRAY_Z - TRAY_H/2)/2 + RACK_H/4). That center formula is wrong. Let me fix drops to span from rack top (RACK_H) up to tray bottom, centered correctly.

Let me fix the cylinder axes with explicit rotation matrices and fix drop/whip geometry.