# Detailed tool catalog

796 primary-verified entries. [Short directory](README.md) · [Offline search](index.html).

Detailed profiles and compact verified links are separated below. A compact link is not a claim that installation, license, pricing, or functionality was fully reviewed.

Model/effort suggestions are editorial recommendations. Costs and licenses may change; verify the original source before relying on them. Primary verification is a source check, not a performance test.

## 3D modeling &amp; animation

### [ActionMeshV2](<https://github.com/facebookresearch/actionmeshv2>)

**What it is:** repo · local · Research pipeline to drive a fixed 3D object or Gaussian splat with motion from a video, producing time\-varying geometry\.

- **Setup:** Python/PyTorch 2\.4\+, NVIDIA CUDA GPU, model weights and reference footage that you can use\.
- **Access and cost:** Royalty\-free permitted noncommercial research; hardware/compute required\.
- **License:** FAIR Noncommercial Research License v1 for research materials\.
- **Suggested model effort:** High
- **Limits / check first:** Not suitable as an automatically commercial game asset pipeline; verify deforming geometry, retopology and video permissions\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/facebookresearch/actionmeshv2>) · [Source 2](<https://github.com/facebookresearch/ActionMeshV2>) · [Source 3](<https://github.com/facebookresearch/ActionMeshV2/blob/HEAD/README.md>) · [Source 4](<https://github.com/facebookresearch/ActionMeshV2/blob/HEAD/LICENSE.txt>) · [Source 5](<https://huggingface.co/facebook/ActionMeshV2>) · [Source 6](<https://huggingface.co/spaces/facebook/ActionMeshV2>)

### [Animated Drawings](<https://github.com/facebookresearch/animateddrawings>)

**What it is:** repo · local · Transform original childlike drawings into segmented, rigged and moving figures for preschool media\.

- **Setup:** Torch/pose model; use repository setup \(macOS tested earlier versions\)\.
- **Access and cost:** Free local research implementation\.
- **License:** MIT code/weights and Amateur Drawings dataset; ChildlikeSHAPES CC\-BY\-4\.0\.
- **Suggested model effort:** High
- **Limits / check first:** 2D humanlike drawings only, not polished 3D animation; use original artwork\.
- **Tags:** general, 2D character animation
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/facebookresearch/AnimatedDrawings>) · [Source 2](<https://github.com/facebookresearch/AnimatedDrawings/blob/HEAD/README.md>) · [Source 3](<https://github.com/facebookresearch/AnimatedDrawings/blob/HEAD/LICENSE>)

### [armory](<https://github.com/armory3d/armory>)

**What it is:** repo · unknown · Blender\-integrated game authoring and rendering tools\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Public repository metadata verified December 30, 2026
- **License:** License file present; edition\-specific terms not verified
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Check engine targets and add\-on versions; do not assume assets are covered\.
- **Tags:** general, Game engines and 3D authoring
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/armory3d/armory>) · [Source 2](<https://x.com/cryptowluha/status/2134960392505897367>)

### [Blender](<https://github.com/blender/blender>)

**What it is:** repo · local · Editable models, rigging, character animation, materials, Geometry Nodes, light baking and offline rendering\.

- **Setup:** Install official Blender build; use Python API or UI; export glTF\.
- **Access and cost:** Free local; paid add\-ons/assets optional\.
- **License:** GPL\-3\.0 overall; individual files compatible licenses\.
- **Suggested model effort:** High \(suggested reasoning effort; not benchmarked\)
- **Limits / check first:** Rendering cost depends on scene; add\-ons and imported assets have independent terms\. Asset creation and offline baking before export to game or video\.
- **Tags:** general, 3D creation &amp; animation, 3D asset authoring
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/blender/blender>) · [Source 2](<https://github.com/blender/blender/blob/HEAD/README.md>) · [Source 3](<https://github.com/blender/blender/blob/HEAD/COPYING>) · [Source 4](<https://x.com/everyonebpup/status/2137120456121409974>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · Free and open source 3D creation suite; optional assets separate\. (2026-12-30) · [Evidence 1](<https://github.com/blender/blender/blob/HEAD/README.md>)

### [Blender Workflows](<https://github.com/keianhzo/blender-workflows-addon>)

**What it is:** repo · local · Build node\-based repetitive asset/export task pipelines\.

- **Setup:** Install extension and assemble workflow graph\.
- **Access and cost:** Free local code under MPL\-2\.0; dependencies and assets may carry separate terms\.
- **License:** MPL\-2\.0
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** Node coverage evolves; run exports on copies first\. Repository page verified; last maintenance date not independently established\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/keianhzo/Blender-Workflows-Addon>) · [Source 2](<https://blenderartists.org/t/workflows-add-on-free/1557152>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://blenderartists.org/t/workflows-add-on-free/1557152>)

### [blender\-to\-web](<https://github.com/cth9191/blender-to-web>)

**What it is:** repo · unknown · Workflow guidance for matching Blender\-built assets in a Three\.js presentation\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Public repository metadata verified December 30, 2026
- **License:** MIT
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Check material, animation and coordinate\-system parity after export\.
- **Tags:** general, 3D authoring and export
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/cth9191/blender-to-web>) · [Source 2](<https://x.com/0xpromptz/status/2133940464193507428>)

### [cadquery](<https://github.com/cadquery/cadquery>)

**What it is:** repo · local · Author parametric mechanical CAD geometry using Python\.

- **Setup:** Install CadQuery in supported Python/conda environment\.
- **Access and cost:** Local; no service required
- **License:** Apache\-2\.0\.
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Not sculpting or photorealistic game art\. Design intent still needs dimensional and topology checks; not a mesh animation or sculpting tool\.
- **Tags:** 3d, cad &amp; pipelines, local, 3D, CAD &amp; pipelines, general, CAD &amp; parametric modeling, CAD &amp; engineering
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/CadQuery/cadquery>) · [Source 2](<https://github.com/CadQuery/cadquery/blob/master/README.md>) · [Source 3](<https://github.com/CadQuery/cadquery/blob/master/LICENSE>) · [Source 4](<https://github.com/CadQuery/cadquery/blob/HEAD/README.md>) · [Source 5](<https://github.com/CadQuery/cadquery/blob/HEAD/LICENSE>) · [Source 6](<https://x.com/everyonebpup/status/2137120456121409974>)

### [colmap](<https://github.com/colmap/colmap>)

**What it is:** repo · local · Recover camera poses and 3D structure from overlapping image sets\.

- **Setup:** Install binary/build; follow image reconstruction workflow\.
- **Access and cost:** Local; optional GPU acceleration
- **License:** BSD\-3\-Clause
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Need image overlap, quality and permission; no guaranteed dense reconstruction\. Capture quality, compute and dependencies affect results; check photo rights\.
- **Tags:** 3d, cad &amp; pipelines, local, 3D, CAD &amp; pipelines, general, 3D reconstruction
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/colmap/colmap>) · [Source 2](<https://github.com/colmap/colmap/blob/main/README.md>) · [Source 3](<https://github.com/colmap/colmap/blob/main/LICENSE>) · [Source 4](<https://x.com/cryptowluha/status/2134960392505897367>)

### [DragonGraph Geometry Nodes](<https://github.com/breathfang/breathfanggeonodes>)

**What it is:** repo · local · Reuse procedural geometry node groups instead of reconstructing common generators\.

- **Setup:** Download \.blend library and append appropriate nodes\.
- **Access and cost:** Free local code under GPL\-3\.0; dependencies and assets may carry separate terms\.
- **License:** GPL\-3\.0
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** Author describes beta work; check Blender version/group interfaces\. Repository page verified; last maintenance date not independently established\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/Breathfang/BreathfangGeoNodes>) · [Source 2](<https://blenderartists.org/t/free-dragongraphs-toolset-packs-geometry-nodes-150-geometry-nodes-wip/1635458>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://blenderartists.org/t/free-dragongraphs-toolset-packs-geometry-nodes-150-geometry-nodes-wip/1635458>)

### [EZ Curved Lines 2D](<https://github.com/teaching-myself-godot/ez-curved-lines-2d>)

**What it is:** repo · local · Create editable vector curves and export native Godot shapes or sprites\.

- **Setup:** Install Godot editor plugin; animate with AnimationPlayer\.
- **Access and cost:** Free local code under MIT; dependencies and assets may carry separate terms\.
- **License:** MIT
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** Raster/shape export and complex visual effects differ\. Last repository push 2026\-12\-29\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/Teaching-myself-Godot/ez-curved-lines-2d>) · [Source 2](<https://forum.godotengine.org/t/i-drew-a-my-little-pony-in-editor-using-my-plugin-would-love-some-feedback/135775>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://forum.godotengine.org/t/i-drew-a-my-little-pony-in-editor-using-my-plugin-would-love-some-feedback/135775>)

### [Filament](<https://github.com/akshaymaloo/filament>)

**What it is:** repo · local · Preview 3MF and STL files directly in the macOS file workflow\.

- **Setup:** Review macOS Quick Look installation and signing guidance\.
- **Access and cost:** Public repository; check model licenses, hosting/hardware and optional provider fees before use\.
- **License:** MIT
- **Suggested model effort:** Medium
- **Limits / check first:** README and unarchived public repository verified; no installation or independent runtime benchmark\. Community discussion is discovery evidence, not a product\-quality endorsement\.
- **Tags:** community\-discovery, reddit, public repository
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/akshaymaloo/filament>) · [Source 2](<https://github.com/akshaymaloo/filament/blob/main/README.md>) · [Source 3](<https://github.com/akshaymaloo/filament/blob/main/LICENSE>) · [Source 4](<https://www.reddit.com/r/prusa3d/comments/1us78ad/i_built_a_free_native_macos_quick_look_app_for>)

**Documented capabilities (missing = unknown):**

- Offline use: **yes** · README explicitly states local offline operation\. (2026-12-30) · [Evidence 1](<https://github.com/akshaymaloo/filament/blob/main/README.md>)
- Mac compatibility: **yes** · README supports macOS 14\+, Apple silicon and Intel\. (2026-12-30) · [Evidence 1](<https://github.com/akshaymaloo/filament/blob/main/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://www.reddit.com/r/prusa3d/comments/1us78ad/i_built_a_free_native_macos_quick_look_app_for>)

### [FreeCAD](<https://github.com/freecad/freecad>)

**What it is:** repo · local · Parametric engineering models, drawings, and scripted CAD workflows\.

- **Setup:** Install desktop app; use Python scripting when useful\.
- **Access and cost:** Local; no service required
- **License:** LGPL\-2\.1 \(see license for components\)
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Not a game engine\. Use engineering tolerances and validate exported geometry; not mesh sculpting or automatic game optimization\.
- **Tags:** 3d, cad &amp; pipelines, local, 3D, CAD &amp; pipelines, general, CAD &amp; parametric modeling, CAD &amp; engineering
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/FreeCAD/FreeCAD>) · [Source 2](<https://github.com/FreeCAD/FreeCAD/blob/main/README.md>) · [Source 3](<https://github.com/FreeCAD/FreeCAD/blob/main/LICENSE>) · [Source 4](<https://github.com/FreeCAD/FreeCAD/blob/HEAD/README.md>) · [Source 5](<https://github.com/FreeCAD/FreeCAD/blob/HEAD/LICENSE>) · [Source 6](<https://x.com/everyonebpup/status/2137120456121409974>)

### [FreeMoCap](<https://github.com/freemocap/freemocap>)

**What it is:** repo · unknown · Record multi\-camera markerless human motion to make editable motion\-capture data\.

- **Setup:** Python/uv; CPU extra on macOS, CUDA extra on eligible NVIDIA setups\.
- **Access and cost:** Free software; camera hardware/storage required\.
- **License:** AGPL\-3\.0\.
- **Suggested model effort:** High \(suggested reasoning effort; not benchmarked\)
- **Limits / check first:** Calibration, lighting, occlusion and retargeting determine usable animation; get participant consent\. Original performance capture with explicit participant consent\.
- **Tags:** general, Character &amp; motion capture, Rigging and motion capture
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/freemocap/freemocap>) · [Source 2](<https://github.com/freemocap/freemocap/blob/HEAD/README.md>) · [Source 3](<https://github.com/freemocap/freemocap/blob/HEAD/LICENSE>) · [Source 4](<https://x.com/everyonebpup/status/2137120456121409974>)

### [Gaussian Splat Lite](<https://github.com/williamliu-1997/gaussian-splat-lite>)

**What it is:** repo · local · Stream splat captures with LOD, edit appearance and composite depth against Three\.js geometry\.

- **Setup:** Install npm package; follow Three\.js renderer examples\.
- **Access and cost:** Free local code under Apache\-2\.0; dependencies and assets may carry separate terms\.
- **License:** Apache\-2\.0
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** WebGPU/WebGL2 support differs; captured assets have separate rights\. Last repository push 2026\-12\-29\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/WilliamLiu-1997/Gaussian-Splat-Lite>) · [Source 2](<https://discourse.threejs.org/t/gaussian-splat-lite-1-0-webgpu-streaming-lod-and-depth-rendering-for-three-js/94234>)

**Documented capabilities (missing = unknown):**

- Browser-based: **yes** · Browser runtime or web interface described by maintainers\. (2026-12-30) · [Evidence 1](<https://github.com/WilliamLiu-1997/Gaussian-Splat-Lite>) · [Evidence 2](<https://discourse.threejs.org/t/gaussian-splat-lite-1-0-webgpu-streaming-lod-and-depth-rendering-for-three-js/94234>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://discourse.threejs.org/t/gaussian-splat-lite-1-0-webgpu-streaming-lod-and-depth-rendering-for-three-js/94234>)

### [gsplat](<https://github.com/nerfstudio-project/gsplat>)

**What it is:** repo · local · CUDA rasterization building blocks for Gaussian splat training/render research\.

- **Setup:** Python/PyTorch 2\.7\+, compatible CUDA compiler/build\.
- **Access and cost:** Free local library; CUDA compute\.
- **License:** Apache\-2\.0\.
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Higher\-level camera/capture/scene workflow needed; not native no\-GPU Mac\-first\. Do not confuse rendered appearance with metrically accurate geometry\.
- **Tags:** general, 3D reconstruction, maps &amp; spatial, local, Maps &amp; spatial, Mapping &amp; spatial
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/nerfstudio-project/gsplat>) · [Source 2](<https://github.com/nerfstudio-project/gsplat/blob/HEAD/README.md>) · [Source 3](<https://github.com/nerfstudio-project/gsplat/blob/HEAD/LICENSE>) · [Source 4](<https://github.com/nerfstudio-project/gsplat/blob/main/README.md>) · [Source 5](<https://github.com/nerfstudio-project/gsplat/blob/main/LICENSE>)

### [Harmonic Shape Transform](<https://github.com/sel8888/harmonic-shape-transform-2026-koncept>)

**What it is:** repo · local · Experiment with mesh correspondence and automated weight\-transfer research\.

- **Setup:** Follow Blender Python test/benchmark add\-on instructions\.
- **Access and cost:** Public code visible; commercial rights/cost not verified\.
- **License:** License not identified by primary repository metadata; verify explicit terms before reuse\.
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** Author benchmark claims unreplicated; experimental not production rigging\. Repository page verified; last maintenance date not independently established\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/sel8888/harmonic-shape-transform-2026-koncept>) · [Source 2](<https://blenderartists.org/t/hst-ultra-fast-semantic-correspondence-sota-results-i-need-your-help-community/1639799>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://blenderartists.org/t/hst-ultra-fast-semantic-correspondence-sota-results-i-need-your-help-community/1639799>)

### [Hunyuan3D 2\.1](<https://github.com/tencent-hunyuan/hunyuan3d-2.1>)

**What it is:** repo · unknown · Image\-conditioned mesh and PBR texture generation for original prototype props\.

- **Setup:** Official README cites 10 GB shape, 21 GB texture, 29 GB combined VRAM; texture CUDA/C\+\+ extensions\.
- **Access and cost:** Downloadable under license; high GPU cost\.
- **License:** Custom Tencent Hunyuan 3D 2\.1 community license; territorial terms\.
- **Suggested model effort:** Extra High \(suggested reasoning effort; not benchmarked\)
- **Limits / check first:** Generated mesh needs topology, UV, rig and game optimization; check custom usage and country restrictions\. Prop creation experiments; check weight license and compute\.
- **Tags:** general, 3D asset generation, Generative visual assets, Image generation &amp; design
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1>) · [Source 2](<https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1/blob/HEAD/README.md>) · [Source 3](<https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1/blob/HEAD/LICENSE>) · [Source 4](<https://x.com/everyonebpup/status/2137120456121409974>)

### [ldraw\-nova](<https://github.com/anteloc/ldraw-nova>)

**What it is:** repo · unknown · Construct digital brick\-style 3D models via agent\-controlled authoring\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Public repository metadata verified December 30, 2026
- **License:** AGPL\-3\.0
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Review part\-library and trademark terms separately from tool source\.
- **Tags:** general, CAD and 3D authoring
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/anteloc/ldraw-nova>) · [Source 2](<https://x.com/renproton/status/2134008163154403406>)

### [Lottie Godot](<https://github.com/byyourself22/lottie-godot>)

**What it is:** repo · local · Replay compatible Lottie vector animations in Godot\.

- **Setup:** Install Godot integration; import supported Lottie JSON\.
- **Access and cost:** Public code visible; commercial rights/cost not verified\.
- **License:** License not identified by primary repository metadata; verify explicit terms before reuse\.
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** Lottie features and mobile performance vary; unsupported effects need baking\. Repository page verified; last maintenance date not independently established\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/byyourself22/Lottie-godot>) · [Source 2](<https://forum.godotengine.org/t/looking-for-advice-tips-and-tricks-on-playing-a-massive-2d-animation-on-mobile-phones/138624/17>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://forum.godotengine.org/t/looking-for-advice-tips-and-tricks-on-playing-a-massive-2d-animation-on-mobile-phones/138624/17>)

### [manifold](<https://github.com/elalish/manifold>)

**What it is:** repo · local · Perform robust boolean mesh operations for solid geometry\.

- **Setup:** Install language bindings or build C\+\+/WebAssembly\.
- **Access and cost:** Local or browser
- **License:** Apache\-2\.0\.
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Does not validate all downstream manufacturing constraints\. A manifold mesh is not necessarily aesthetically or topologically good for animation\.
- **Tags:** 3d, cad &amp; pipelines, local, 3D, CAD &amp; pipelines, general, Geometry processing
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/elalish/manifold>) · [Source 2](<https://github.com/elalish/manifold/blob/master/README.md>) · [Source 3](<https://github.com/elalish/manifold/blob/master/LICENSE>) · [Source 4](<https://github.com/elalish/manifold/blob/HEAD/README.md>) · [Source 5](<https://github.com/elalish/manifold/blob/HEAD/LICENSE>)

### [MaterialX](<https://github.com/academysoftwarefoundation/materialx>)

**What it is:** repo · local · Represent portable material/shader graphs across digital\-content tools\.

- **Setup:** Install SDK or Python bindings using upstream docs\.
- **Access and cost:** Local; no service required
- **License:** Apache\-2\.0
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Check DCC and renderer support for nodes\. Confirm the destination supports the graph nodes; not a renderer itself\.
- **Tags:** 3d, cad &amp; pipelines, local, 3D, CAD &amp; pipelines, general, Shaders and materials, Other AI resources
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/AcademySoftwareFoundation/MaterialX>) · [Source 2](<https://github.com/AcademySoftwareFoundation/MaterialX/blob/main/README.md>) · [Source 3](<https://github.com/AcademySoftwareFoundation/MaterialX/blob/main/LICENSE>) · [Source 4](<https://x.com/cryptowluha/status/2134960392505897367>)

### [MediaPipe](<https://github.com/google-ai-edge/mediapipe>)

**What it is:** repo · local · Hand, pose, face and segmentation pipelines useful for motion input and interactive character controls\.

- **Setup:** Supported Python/JS/mobile Tasks APIs and task models\.
- **Access and cost:** Free local SDK; device compute\.
- **License:** Apache\-2\.0 code; individual bundled models/dependencies may differ\.
- **Suggested model effort:** High \(suggested reasoning effort; not benchmarked\)
- **Limits / check first:** Landmarks aren't a production rig; sensor noise and privacy require care\. Pose reference and animation tooling on consenting subjects\.
- **Tags:** general, Character &amp; motion capture, Rigging and motion capture
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/google-ai-edge/mediapipe>) · [Source 2](<https://github.com/google-ai-edge/mediapipe/blob/HEAD/README.md>) · [Source 3](<https://github.com/google-ai-edge/mediapipe/blob/HEAD/LICENSE>) · [Source 4](<https://x.com/everyonebpup/status/2137120456121409974>)

### [meshlab](<https://github.com/cnr-isti-vclab/meshlab>)

**What it is:** repo · local · Inspect and repair triangle meshes; simplify scans before game import\.

- **Setup:** Install desktop app\.
- **Access and cost:** Local; no service required
- **License:** GPL\-3\.0 \(see license for terms\)
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Model quality must be checked after processing\. Decimation can harm texture coordinates or topology; verify silhouette and materials\.
- **Tags:** 3d, cad &amp; pipelines, local, 3D, CAD &amp; pipelines, general, Geometry processing
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/cnr-isti-vclab/meshlab>) · [Source 2](<https://github.com/cnr-isti-vclab/meshlab/blob/main/README.md>) · [Source 3](<https://github.com/cnr-isti-vclab/meshlab/blob/main/LICENSE.txt>) · [Source 4](<https://github.com/cnr-isti-vclab/meshlab/blob/HEAD/README.md>) · [Source 5](<https://github.com/cnr-isti-vclab/meshlab/blob/HEAD/LICENSE.txt>)

### [meshoptimizer](<https://github.com/zeux/meshoptimizer>)

**What it is:** repo · local · Optimize meshes for rendering and compress mesh data\.

- **Setup:** Use C\+\+/JS library or glTF pipeline integration\.
- **Access and cost:** Local tool; reusable in browser pipelines
- **License:** MIT
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Compare visual error, load cost and decoder compatibility\. Reduce model size, bandwidth and rendering cost\.
- **Tags:** 3d, cad &amp; pipelines, local, 3D, CAD &amp; pipelines, general, 3D asset authoring
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/zeux/meshoptimizer>) · [Source 2](<https://github.com/zeux/meshoptimizer/blob/master/README.md>) · [Source 3](<https://github.com/zeux/meshoptimizer/blob/master/LICENSE.md>)

### [meshy\-mcp\-server](<https://github.com/meshy-dev/meshy-mcp-server>)

**What it is:** repo · unknown · Integrate Meshy's hosted 3D asset\-generation operations into agent workflows\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Public repository metadata verified December 30, 2026
- **License:** MIT \(server code\); hosted service terms separate
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Account, credits and output\-use rights require separate review\.
- **Tags:** general, 3D asset creation
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/meshy-dev/meshy-mcp-server>) · [Source 2](<https://x.com/renproton/status/2134008163154403406>)

### [Mixaify Retarget](<https://github.com/netherby/mixaify-retarget>)

**What it is:** repo · local · Transfer motion from Mixamo skeletons to a Rigify character\.

- **Setup:** Blender 5\+; import FBX and retarget matching rigs\.
- **Access and cost:** Free local code under GPL\-3\.0; dependencies and assets may carry separate terms\.
- **License:** GPL\-3\.0
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** Rig scale and pose require manual alignment; motion rights separate\. Last repository push 2026\-11\-03\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/netherby/mixaify-retarget>) · [Source 2](<https://blenderartists.org/t/addon-mixaify-mixamo-to-rigify/1630129>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://blenderartists.org/t/addon-mixaify-mixamo-to-rigify/1630129>)

### [ml\-sharp](<https://github.com/apple-aiml-research/ml-sharp>)

**What it is:** repo · unknown · Estimate novel views from single\-image input for research and scene workflows\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Public repository metadata verified December 30, 2026
- **License:** License file present; weights and code terms must be checked
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Model requirements and output rights need separate review; not a general game\-ready mesh generator\.
- **Tags:** general, 3D reconstruction
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/apple-aiml-research/ml-sharp>) · [Source 2](<https://x.com/cryptowluha/status/2134960392505897367>)

### [N Bake Tools](<https://github.com/nicuefo/n_bake_tools>)

**What it is:** repo · local · Automate node preparation for ambient occlusion and texture baking\.

- **Setup:** Blender 4\.5; Cycles material preparation workflow\.
- **Access and cost:** Free local code under MIT; dependencies and assets may carry separate terms\.
- **License:** MIT
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** Check UVs and procedural material results manually\. Repository page verified; last maintenance date not independently established\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/Nicuefo/N_Bake_Tools>) · [Source 2](<https://blenderartists.org/t/addon-n-bake-tools-automate-material-node-prep-for-ao-surface-detail-baking/1652708>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://blenderartists.org/t/addon-n-bake-tools-automate-material-node-prep-for-ao-surface-detail-baking/1652708>)

### [Nerfstudio](<https://github.com/nerfstudio-project/nerfstudio>)

**What it is:** repo · local · Train and inspect NeRF/related 3D scene representations from captured photos or videos\.

- **Setup:** Upstream NVIDIA/CUDA install, camera poses/photography pipeline\.
- **Access and cost:** Free local; CUDA GPU and image data\.
- **License:** Apache\-2\.0 library; dataset/model terms separate\.
- **Suggested model effort:** High
- **Limits / check first:** Not automatically editable game geometry; capture rights, camera overlap and training quality matter\.
- **Tags:** general, 3D reconstruction
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/nerfstudio-project/nerfstudio>) · [Source 2](<https://github.com/nerfstudio-project/nerfstudio/blob/HEAD/README.md>) · [Source 3](<https://github.com/nerfstudio-project/nerfstudio/blob/HEAD/LICENSE>)

### [NodeKit](<https://github.com/j10er/nodekit>)

**What it is:** repo · local · Export/import Blender Geometry Nodes as JSON for diffs and collaboration\.

- **Setup:** Install released extension ZIP; export graph JSON\.
- **Access and cost:** Free local code under GPL\-3\.0; dependencies and assets may carry separate terms\.
- **License:** GPL\-3\.0
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** Check round\-trip fidelity and node version compatibility before use\. Repository page verified; last maintenance date not independently established\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/j10er/NodeKit>) · [Source 2](<https://blenderartists.org/t/add-on-nodekit-geometry-nodes-to-json-exporter-and-importer/1602858>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://blenderartists.org/t/add-on-nodekit-geometry-nodes-to-json-exporter-and-importer/1602858>)

### [OctoRig Studio](<https://github.com/octonove/octorig-studio>)

**What it is:** repo · local · Rig characters, map facial motion and export animated GLBs or editable Blender files\.

- **Setup:** Python 3\.11\+, Blender; UniRig backend separate for auto\-rigging\.
- **Access and cost:** Free local code under MIT; dependencies and assets may carry separate terms\.
- **License:** MIT
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** GPU/checkpoint requirements for automatic rigging; facial landmarks need configuration\. Last repository push 2026\-12\-27\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/Octonove/octorig-studio>) · [Source 2](<https://blenderartists.org/t/octorig-studio-for-rigging-and-animation-in-blender/1660304>)

**Documented capabilities (missing = unknown):**

- Codex workflow: **yes** · README gives local MCP setup for Codex\. (2026-12-30) · [Evidence 1](<https://github.com/Octonove/octorig-studio>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://blenderartists.org/t/octorig-studio-for-rigging-and-animation-in-blender/1660304>)

### [Open Mocap Blender](<https://github.com/larenju-rai/open-mocap-blender>)

**What it is:** repo · local · Extract body and hand motion and retarget it in Blender\.

- **Setup:** Blender add\-on; follow model and dependency instructions\.
- **Access and cost:** Free local code under MIT; dependencies and assets may carry separate terms\.
- **License:** MIT
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** Occlusion, pose quality and retargeting require visual review\. Last repository push 2025\-11\-30\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/Larenju-Rai/open-mocap-blender>) · [Source 2](<https://blenderartists.org/t/open-mocap-addon-for-blender-4-0/1621443>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://blenderartists.org/t/open-mocap-addon-for-blender-4-0/1621443>)

### [Open3D](<https://github.com/isl-org/open3d>)

**What it is:** repo · local · Process point clouds, meshes and RGB\-D geometry\.

- **Setup:** Install Python bindings or build C\+\+\.
- **Access and cost:** Local; no service required
- **License:** MIT\.
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Sensor data and registration accuracy matter\. Not an automatic game\-ready scene; calibration, scale and mesh conversion still matter\.
- **Tags:** 3d, cad &amp; pipelines, local, 3D, CAD &amp; pipelines, general, 3D reconstruction &amp; geometry
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/isl-org/Open3D>) · [Source 2](<https://github.com/isl-org/Open3D/blob/main/README.md>) · [Source 3](<https://github.com/isl-org/Open3D/blob/main/LICENSE>) · [Source 4](<https://github.com/isl-org/Open3D/blob/HEAD/README.md>) · [Source 5](<https://github.com/isl-org/Open3D/blob/HEAD/LICENSE>)

### [OpenColorIO](<https://github.com/academysoftwarefoundation/opencolorio>)

**What it is:** repo · local · Keep color transforms consistent between compositing, video editing and 3D rendering\.

- **Setup:** Use CLI or Python/C\+\+ API with a supported color config\.
- **Access and cost:** Local; no service required
- **License:** BSD\-3\-Clause\.
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** A single config does not guarantee calibrated monitors\. Match actual working/display spaces; transforming footage twice causes incorrect colors\.
- **Tags:** 3d, cad &amp; pipelines, local, 3D, CAD &amp; pipelines, general, Color management, Image generation &amp; design
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/AcademySoftwareFoundation/OpenColorIO>) · [Source 2](<https://github.com/AcademySoftwareFoundation/OpenColorIO/blob/main/README.md>) · [Source 3](<https://github.com/AcademySoftwareFoundation/OpenColorIO/blob/main/LICENSE>) · [Source 4](<https://github.com/AcademySoftwareFoundation/OpenColorIO/blob/HEAD/README.md>) · [Source 5](<https://github.com/AcademySoftwareFoundation/OpenColorIO/blob/HEAD/LICENSE>)

### [openexr](<https://github.com/academysoftwarefoundation/openexr>)

**What it is:** repo · local · Read/write HDR EXR images for lighting, compositing and interchange\.

- **Setup:** Install OpenEXR library or bindings\.
- **Access and cost:** Local; no service required
- **License:** BSD\-3\-Clause
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Not an image editor or renderer\.
- **Tags:** 3d, cad &amp; pipelines, local, 3D, CAD &amp; pipelines
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/AcademySoftwareFoundation/openexr>) · [Source 2](<https://github.com/AcademySoftwareFoundation/openexr/blob/main/README.md>) · [Source 3](<https://github.com/AcademySoftwareFoundation/openexr/blob/main/LICENSE.md>)

### [OpenImageIO](<https://github.com/academysoftwarefoundation/openimageio>)

**What it is:** repo · local · Inspect, convert and transform image assets in automated production pipelines\.

- **Setup:** Install oiiotool or Python bindings\.
- **Access and cost:** Local; no service required
- **License:** Apache\-2\.0\.
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Check format\-specific metadata per export\. Supported formats depend on build plugins; preserve metadata, bit depth and color spaces deliberately\.
- **Tags:** 3d, cad &amp; pipelines, local, 3D, CAD &amp; pipelines, general, Image pipelines &amp; formats, Image generation &amp; design
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/AcademySoftwareFoundation/OpenImageIO>) · [Source 2](<https://github.com/AcademySoftwareFoundation/OpenImageIO/blob/main/README.md>) · [Source 3](<https://github.com/AcademySoftwareFoundation/OpenImageIO/blob/main/LICENSE.md>) · [Source 4](<https://github.com/AcademySoftwareFoundation/OpenImageIO/blob/HEAD/README.md>) · [Source 5](<https://github.com/AcademySoftwareFoundation/OpenImageIO/blob/HEAD/LICENSE.md>)

### [OpenJSCAD\.org](<https://github.com/jscad/openjscad.org>)

**What it is:** repo · local · Use JavaScript to construct editable CAD\-style geometry\.

- **Setup:** Use CLI or browser project; see repository\.
- **Access and cost:** Local or browser; no AI account
- **License:** MIT\.
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Mesh export quality does not imply manufacturability\. The output is not automatically manufacturable or animation\-ready; verify booleans\.
- **Tags:** 3d, cad &amp; pipelines, local, 3D, CAD &amp; pipelines, general, CAD &amp; parametric modeling, CAD &amp; engineering
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/jscad/OpenJSCAD.org>) · [Source 2](<https://github.com/jscad/OpenJSCAD.org/blob/master/README.md>) · [Source 3](<https://github.com/jscad/OpenJSCAD.org/blob/master/LICENSE>) · [Source 4](<https://github.com/jscad/OpenJSCAD.org/blob/HEAD/README.md>) · [Source 5](<https://github.com/jscad/OpenJSCAD.org/blob/HEAD/LICENSE>)

### [openscad](<https://github.com/openscad/openscad>)

**What it is:** repo · local · Create deterministic constructive\-solid\-geometry models from code\.

- **Setup:** Install desktop CLI/editor\.
- **Access and cost:** Local; no service required
- **License:** GPL\-2\.0 with CGAL exception \(read terms\)
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Primarily CAD\-style solids, not skeletal animation\. Not a surface sculpting tool; high mesh tessellation can hamper real\-time use\.
- **Tags:** 3d, cad &amp; pipelines, local, 3D, CAD &amp; pipelines, general, CAD &amp; parametric modeling, CAD &amp; engineering
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/openscad/openscad>) · [Source 2](<https://github.com/openscad/openscad/blob/master/README.md>) · [Source 3](<https://github.com/openscad/openscad/blob/master/COPYING>) · [Source 4](<https://github.com/openscad/openscad/blob/HEAD/README.md>) · [Source 5](<https://github.com/openscad/openscad/blob/HEAD/COPYING>) · [Source 6](<https://x.com/everyonebpup/status/2137120456121409974>)

### [OpenUSD](<https://github.com/pixaranimationstudios/openusd>)

**What it is:** repo · local · Describe and assemble large layered 3D scenes\.

- **Setup:** Install USD toolkit or use DCC integration\.
- **Access and cost:** Local; no service required
- **License:** Tomorrow Open Source Technology License 1\.0 \(read terms\)
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Check renderer and DCC support of schemas\. Larger studio asset workflows and interchange\.
- **Tags:** 3d, cad &amp; pipelines, local, 3D, CAD &amp; pipelines, general, 3D asset authoring
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/PixarAnimationStudios/OpenUSD>) · [Source 2](<https://github.com/PixarAnimationStudios/OpenUSD/blob/dev/README.md>) · [Source 3](<https://github.com/PixarAnimationStudios/OpenUSD/blob/dev/LICENSE.txt>) · [Source 4](<https://x.com/everyonebpup/status/2137120456121409974>)

### [openvdb](<https://github.com/academysoftwarefoundation/openvdb>)

**What it is:** repo · local · Represent sparse volumetric data in simulation and rendering pipelines\.

- **Setup:** Build/install C\+\+ library or compatible DCC tools\.
- **Access and cost:** Local; no service required
- **License:** Apache\-2\.0\.
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** High\-resolution volumetrics can be expensive\. Volume formats still require renderer\-specific integration; not a browser effect by itself\.
- **Tags:** 3d, cad &amp; pipelines, local, 3D, CAD &amp; pipelines, general, Volume formats &amp; simulation, Data, science &amp; visualization
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/AcademySoftwareFoundation/openvdb>) · [Source 2](<https://github.com/AcademySoftwareFoundation/openvdb/blob/master/README.md>) · [Source 3](<https://github.com/AcademySoftwareFoundation/openvdb/blob/master/LICENSE>) · [Source 4](<https://github.com/AcademySoftwareFoundation/openvdb/blob/HEAD/README.md>) · [Source 5](<https://github.com/AcademySoftwareFoundation/openvdb/blob/HEAD/LICENSE>)

### [Pencil2D](<https://github.com/pencil2d/pencil>)

**What it is:** repo · local · Draw frame\-by\-frame raster/vector animation with onion\-skin and simple timeline tools\.

- **Setup:** Install platform release\.
- **Access and cost:** Free local\.
- **License:** GPL\-2\.0 per repository metadata\.
- **Suggested model effort:** Low
- **Limits / check first:** Manual art/animation workload remains; useful for sketch sequences rather than automatic cinema\. README and repository identity checked; no installation, technical benchmark, or pricing verification performed\.
- **Tags:** general, 2D character animation, animation &amp; motion graphics, Animation &amp; motion graphics
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/pencil2d/pencil>) · [Source 2](<https://github.com/pencil2d/pencil/blob/HEAD/README.md>) · [Source 3](<https://github.com/pencil2d/pencil/blob/master/README.md>)

### [PyMeshLab](<https://github.com/cnr-isti-vclab/pymeshlab>)

**What it is:** repo · local · Automate MeshLab filters for geometric asset preparation\.

- **Setup:** Use Python package in isolated environment\.
- **Access and cost:** Local; no service required
- **License:** GPL\-3\.0 \(see license for terms\)
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Native dependencies may vary by platform\.
- **Tags:** 3d, cad &amp; pipelines, local, 3D, CAD &amp; pipelines
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/cnr-isti-vclab/PyMeshLab>) · [Source 2](<https://github.com/cnr-isti-vclab/PyMeshLab/blob/main/README.md>) · [Source 3](<https://github.com/cnr-isti-vclab/PyMeshLab/blob/main/LICENSE>)

### [PyVista](<https://github.com/pyvista/pyvista>)

**What it is:** repo · local · Python/VTK\-based visualization of scientific meshes, contours and volumetric results for explainers or debugging\.

- **Setup:** Python package; compatible VTK and graphics setup\.
- **Access and cost:** Free local\.
- **License:** MIT\.
- **Suggested model effort:** Medium
- **Limits / check first:** Scientific data representation must be checked; visual render alone isn't validation\.
- **Tags:** general, 3D scientific visuals
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/pyvista/pyvista>) · [Source 2](<https://github.com/pyvista/pyvista/blob/HEAD/README.md>) · [Source 3](<https://github.com/pyvista/pyvista/blob/HEAD/LICENSE>) · [Source 4](<https://x.com/everyonebpup/status/2137120456121409974>)

### [Retarget](<https://github.com/kbsbaudrice/retarget>)

**What it is:** repo · local · Convert skeleton rigs and transfer animations with presets\.

- **Setup:** Install in Blender 5\+; verify source/target bone mapping\.
- **Access and cost:** Free local code under GPL\-3\.0; dependencies and assets may carry separate terms\.
- **License:** GPL\-3\.0
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** Preset and custom rig coverage differs; inspect root motion\. Last repository push 2026\-12\-21\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/KBSBAUDRICE/Retarget>) · [Source 2](<https://blenderartists.org/t/addon-retarget-fork-of-expy-kit-and-animaide/1620437>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://blenderartists.org/t/addon-retarget-fork-of-expy-kit-and-animaide/1620437>)

### [Rhubarb Lip Sync](<https://github.com/danielswolf/rhubarb-lip-sync>)

**What it is:** repo · local · Generate mouth\-shape timing charts from supplied narration to drive 2D/3D character lip\-sync\.

- **Setup:** Download/build binary; supply consented recorded or synthesized speech and export cue data\.
- **Access and cost:** Free local CLI\.
- **License:** MIT\.
- **Suggested model effort:** Medium
- **Limits / check first:** Recognizer/language quality varies; phonemes and facial emotion still need hand review\.
- **Tags:** general, Character animation
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/DanielSWolf/rhubarb-lip-sync>) · [Source 2](<https://github.com/DanielSWolf/rhubarb-lip-sync/blob/HEAD/LICENSE.md>)

### [SuperSplat](<https://github.com/playcanvas/supersplat>)

**What it is:** repo · unknown · Browser\-based inspection and editing of Gaussian splats, useful for terrain/photo capture experiments\.

- **Setup:** Web editor or local build, compatible browser and splat data\.
- **Access and cost:** Free source/editor; optional hosting/publishing may cost\.
- **License:** MIT\.
- **Suggested model effort:** Medium
- **Limits / check first:** Splats are not conventional collision meshes; optimize for device memory and verify export\. Source license does not cover captured people, property or third\-party splats\.
- **Tags:** general, 3D reconstruction
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/playcanvas/supersplat>) · [Source 2](<https://github.com/playcanvas/supersplat/blob/HEAD/README.md>) · [Source 3](<https://github.com/playcanvas/supersplat/blob/HEAD/LICENSE>) · [Source 4](<https://x.com/cryptowluha/status/2134960392505897367>)

### [Synfig](<https://github.com/synfig/synfig>)

**What it is:** repo · local · 2D vector animation and interpolation with layers/bones for reusable character movement\.

- **Setup:** Download platform release; use vector rig/timeline\.
- **Access and cost:** Free local\.
- **License:** GPL\-3\.0\-or\-later\.
- **Suggested model effort:** Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\.
- **Limits / check first:** Complex character performance, lighting and timing need creative review\. README and repository identity checked; no installation, technical benchmark, or pricing verification performed\.
- **Tags:** general, 2D character animation, animation &amp; motion graphics, Animation &amp; motion graphics
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/synfig/synfig>) · [Source 2](<https://github.com/synfig/synfig/blob/HEAD/README.md>) · [Source 3](<https://github.com/synfig/synfig/blob/HEAD/LICENSE>) · [Source 4](<https://github.com/synfig/synfig/blob/master/README.md>) · [Source 5](<https://github.com/synfig/synfig/blob/master/LICENSE>)

### [TexOps](<https://github.com/jr3dful/texops>)

**What it is:** repo · local · Pack channels and create converted/tileable texture maps in Blender\.

- **Setup:** Install extension and use Image Editor\.
- **Access and cost:** Free local code under GPL\-3\.0; dependencies and assets may carry separate terms\.
- **License:** GPL\-3\.0
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** Automated texture conversions need close\-up QC; preserve source artwork\. Repository page verified; last maintenance date not independently established\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/JR3DFUL/texops>) · [Source 2](<https://blenderartists.org/t/texops-addon-extension/1625685>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://blenderartists.org/t/texops-addon-extension/1625685>)

### [text\-to\-cad](<https://github.com/earthtojake/text-to-cad>)

**What it is:** repo · unknown · Explore natural\-language creation of parametric physical\-product designs\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Public repository metadata verified December 30, 2026
- **License:** MIT
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Check dimensional accuracy and manufacturability before relying on a design\.
- **Tags:** general, CAD and design
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/earthtojake/text-to-cad>) · [Source 2](<https://x.com/cryptowluha/status/2134960392505897367>)

### [threejs\-procedural\-animals](<https://github.com/majidmanzarpour/threejs-procedural-animals>)

**What it is:** repo · unknown · Generate stylized or procedural animal rigs and locomotion inside Three\.js\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Public repository metadata verified December 30, 2026
- **License:** MIT
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Validate rig motion and performance on the final device\.
- **Tags:** general, Character and animation
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/majidmanzarpour/threejs-procedural-animals>) · [Source 2](<https://x.com/renproton/status/2134008163154403406>)

### [TRELLIS\.2](<https://github.com/microsoft/trellis.2>)

**What it is:** repo · local · Image\-to\-3D generation using structured latent representation with material\-aware textured mesh output\.

- **Setup:** CUDA\-compatible GPU, recommended CUDA 12\.4 and project\-specific install\.
- **Access and cost:** Free local code/downloadable model; dedicated GPU cost\.
- **License:** MIT code; model weights/dependencies verify checkpoint terms\.
- **Suggested model effort:** Extra High \(suggested reasoning effort; not benchmarked\)
- **Limits / check first:** Not a replacement for retopology, collisions or actual engine lighting tests\. Prop candidates; check VRAM, weight access and rights before use\.
- **Tags:** general, 3D asset generation, Generative visual assets, Image generation &amp; design
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/microsoft/TRELLIS.2>) · [Source 2](<https://github.com/microsoft/TRELLIS.2/blob/HEAD/README.md>) · [Source 3](<https://github.com/microsoft/TRELLIS.2/blob/HEAD/LICENSE>) · [Source 4](<https://x.com/everyonebpup/status/2137120456121409974>)

### [trimesh](<https://github.com/mikedh/trimesh>)

**What it is:** repo · local · Inspect, convert and manipulate triangle meshes in Python\.

- **Setup:** Install Python package and needed optional dependencies\.
- **Access and cost:** Local; no service required
- **License:** MIT\.
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Not a materials/shader authoring system\. Repair can change geometry; keep originals and validate output\. Not a replacement for engine import testing\.
- **Tags:** 3d, cad &amp; pipelines, local, 3D, CAD &amp; pipelines, general, Geometry processing
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/mikedh/trimesh>) · [Source 2](<https://github.com/mikedh/trimesh/blob/main/README.md>) · [Source 3](<https://github.com/mikedh/trimesh/blob/main/LICENSE.md>) · [Source 4](<https://github.com/mikedh/trimesh/blob/HEAD/README.md>) · [Source 5](<https://github.com/mikedh/trimesh/blob/HEAD/LICENSE.md>)

### [Tripo Studio MCP](<https://github.com/tripo-developer/tripo-studio-mcp>)

**What it is:** repo · hosted · Generate and refine meshes, texture them, rig characters and export interchange formats from an MCP\-compatible agent\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Public repository; OAuth account and credit\-gated cloud service
- **License:** No repo license field verified; service terms apply
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Check credit costs and output rights first\. Use licensed reference imagery; review topology and animation before export\.
- **Tags:** general, 3D modeling and rigging
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/Tripo-Developer/Tripo-Studio-MCP>)

### [TripoSR](<https://github.com/vast-ai-research/triposr>)

**What it is:** repo · local · Single\-image 3D reconstruction for quick concept props and mesh drafts\.

- **Setup:** PyTorch, model weights; \~6 GB VRAM for default image input per repo\.
- **Access and cost:** Free local; optional GPU\.
- **License:** MIT for source and pretrained models per README\.
- **Suggested model effort:** High \(suggested reasoning effort; not benchmarked\)
- **Limits / check first:** Often imperfect back surfaces and geometry; retopology/materials needed\. Rapid baseline for comparing original generated assets\.
- **Tags:** general, 3D asset generation, Generative visual assets, Image generation &amp; design
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/VAST-AI-Research/TripoSR>) · [Source 2](<https://github.com/VAST-AI-Research/TripoSR/blob/HEAD/README.md>) · [Source 3](<https://github.com/VAST-AI-Research/TripoSR/blob/HEAD/LICENSE>) · [Source 4](<https://x.com/everyonebpup/status/2137120456121409974>)

### [VGGT](<https://github.com/facebookresearch/vggt>)

**What it is:** repo · unknown · Estimate camera, depth and 3D point structure from images as a reconstruction bootstrap\.

- **Setup:** Python/PyTorch and checkpoint, choose input image set\.
- **Access and cost:** Downloadable subject to license; GPU compute\. Use exact commercial checkpoint if permitted\.
- **License:** Custom VGGT License v1 \(July 29, 2025\); commercial use permitted under conditions only with VGGT\-1B\-Commercial checkpoint per README; excludes military applications\.
- **Suggested model effort:** High
- **Limits / check first:** Estimated scene geometry isn't survey ground truth or production mesh; commercial use limitations depend on current terms\.
- **Tags:** general, Image\-to\-3D reconstruction
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/facebookresearch/vggt>) · [Source 2](<https://github.com/facebookresearch/vggt/blob/HEAD/README.md>) · [Source 3](<https://github.com/facebookresearch/vggt/blob/HEAD/LICENSE.txt>) · [Source 4](<https://huggingface.co/facebook/VGGT-1B-Commercial>)

## Agents, MCP &amp; integrations

### [A2UI](<https://github.com/a2ui-project/a2ui>)

**What it is:** repo · both · Render schema\-described agent interfaces using application\-native components, rather than executing arbitrary generated UI code\.

- **Setup:** Choose the matching framework renderer and local example; configure agent API separately\.
- **Access and cost:** Free source framework; hosting and agent inference costs separate\.
- **License:** Apache\-2\.0
- **Suggested model effort:** High
- **Limits / check first:** Treat streamed UI descriptions as untrusted data; preserve authorization for actions and validate schemas\. Default\-branch commit dated 2026\-12\-29\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/a2ui-project/a2ui>) · [Source 2](<https://github.com/a2ui-project/a2ui/blob/HEAD/README.md>) · [Source 3](<https://github.com/a2ui-project/a2ui/commit/93730e57acf2d653f9b572da1d2ed094840c03d7>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/jastfan/github-trending/blob/main/archives/2026-12/2026-12-25.md>)

### [Agent Hangar](<https://github.com/valteresj2/agent-hangar>)

**What it is:** repo · both · Orchestrate team agents in containers with explicit approvals and an audit trail\.

- **Setup:** Use documented Docker or Kubernetes deployment; review agent credentials and gateway configuration\.
- **Access and cost:** Apache source; hosting/model charges separate\.
- **License:** Apache\-2\.0
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** Early implementation; do not infer production security from a demo\. Sandbox, approval and secret scopes need testing\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, dev\-community
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/valteresj2/agent-hangar>) · [Source 2](<https://github.com/valteresj2/agent-hangar/blob/HEAD/README.md>) · [Source 3](<https://github.com/valteresj2/agent-hangar/blob/HEAD/LICENSE>) · [Source 4](<https://dev.to/valteresj/i-built-an-open-source-platform-where-ai-agents-work-like-governed-employees-and-now-they-can-use-1e0g>)

**Documented capabilities (missing = unknown):**

- Codex workflow: **yes** · Codex agent support documented (2026-12-30) · [Evidence 1](<https://github.com/valteresj2/agent-hangar/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://dev.to/valteresj/i-built-an-open-source-platform-where-ai-agents-work-like-governed-employees-and-now-they-can-use-1e0g>)

### [AI Workspace](<https://github.com/munraitoo13/obsidian-ai-workspace>)

**What it is:** repo · unknown · Connect Obsidian to local agent CLIs over ACP with user\-reviewed permissions and vault context\.

- **Setup:** Install desktop plugin and configure ACP client; reuse existing CLI authentication\.
- **Access and cost:** Public repository; check third\-party model, app, provider and hardware costs separately\. No purchase or setup performed\.
- **License:** MIT
- **Suggested model effort:** High
- **Limits / check first:** Mac experimental in announcement; note rollback cannot undo external shell side effects\. Community announcement is discovery evidence; no independent runtime or security audit\.
- **Tags:** community\-discovery, obsidian\-forum
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/munraitoo13/obsidian-ai-workspace>) · [Source 2](<https://github.com/munraitoo13/obsidian-ai-workspace/blob/main/README.md>) · [Source 3](<https://github.com/munraitoo13/obsidian-ai-workspace/blob/main/LICENSE>) · [Source 4](<https://forum.obsidian.md/t/ai-workspace-connect-local-acp-ai-agents-antigravity-claude-code-codex-opencode-to-obsidian/122594>)

**Documented capabilities (missing = unknown):**

- Codex workflow: **yes** · README explicitly lists Codex ACP; macOS experimental, so no Mac flag\. (2026-12-30) · [Evidence 1](<https://github.com/munraitoo13/obsidian-ai-workspace/blob/main/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://forum.obsidian.md/t/ai-workspace-connect-local-acp-ai-agents-antigravity-claude-code-codex-opencode-to-obsidian/122594>)

### [Amazon NeptuneMemory](<https://github.com/aws/neptune-memory>)

**What it is:** repo · both · Back agent memory with a graph database and retrieval for connected workflows\.

- **Setup:** Python3\.10–3\.13, Git and AWS credentials; review provisioning and daemon instructions first\.
- **Access and cost:** Apache client; Neptune Analytics, Bedrock and S3 can incur charges\.
- **License:** Apache\-2\.0
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** Consider personal\-data retention and cloud costs; no independently verified token savings or hosted\-graph benchmark\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, dev\-community
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/aws/neptune-memory>) · [Source 2](<https://github.com/aws/neptune-memory/blob/HEAD/README.md>) · [Source 3](<https://github.com/aws/neptune-memory/blob/HEAD/LICENSE>) · [Source 4](<https://dev.to/damogallagher/neptunememory-open-source-graph-memory-for-coding-agents-on-neptune-analytics-33pb>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · macOS launchd setup documented (2026-12-30) · [Evidence 1](<https://github.com/aws/neptune-memory/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://dev.to/damogallagher/neptunememory-open-source-graph-memory-for-coding-agents-on-neptune-analytics-33pb>)

### [Chrome DevTools MCP](<https://github.com/chromedevtools/chrome-devtools-mcp>)

**What it is:** repo · local · Direct browser\-developer tooling for network, console, page debugging and performance investigation\.

- **Setup:** Configure official server and controlled browser session; use authorized sites only\.
- **Access and cost:** No model built into tool runtime; agent/model quotas separate\.
- **License:** BSD 3\-Clause "New" or "Revised" License
- **Suggested model effort:** Use specific DevTools evidence to resolve hard browser issues, then record deterministic checks\.
- **Limits / check first:** README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. Verify server permission scope and use least\-privilege credentials\.
- **Tags:** general, MCP and agent integration, coding &amp; agent workflows, integration, Coding &amp; agent workflows, Coding agents &amp; skills
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/ChromeDevTools/chrome-devtools-mcp>) · [Source 2](<https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/README.md>) · [Source 3](<https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/LICENSE>)

### [GitHub MCP Server](<https://github.com/github/github-mcp-server>)

**What it is:** repo · both · Connect agents to issues, pull requests, repository data and GitHub workflows\.

- **Setup:** Use official local server or GitHub\-hosted endpoint with scoped authorization\.
- **Access and cost:** GitHub product/account limits and infrastructure costs separate\.
- **License:** MIT License
- **Suggested model effort:** Medium for issue triage; review access scopes and mutations\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, MCP and agent integration
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/github/github-mcp-server>)

### [Google Agents CLI](<https://github.com/google/agents-cli>)

**What it is:** repo · both · Scaffold, evaluate and deploy ADK\-based agents in a local command workspace\.

- **Setup:** Python3\.11\+, uv, Node; uvx 'google\-agents\-cli&gt;=2\.0\.0a0' ui for alpha workspace\.
- **Access and cost:** Apache source; cloud resources and model requests billed separately\.
- **License:** Apache\-2\.0
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** 2\.0 agent workspace is alpha; test isolated before adopting over existing 1\.x workflows\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, dev\-community
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/google/agents-cli>) · [Source 2](<https://github.com/google/agents-cli/blob/HEAD/README.md>) · [Source 3](<https://github.com/google/agents-cli/blob/HEAD/LICENSE>) · [Source 4](<https://dev.to/googlecloud/agents-cli-20-alpha-cli-for-coding-agents-command-center-for-humans-1maf>)

**Documented capabilities (missing = unknown):**

- Browser-based: **yes** · Local command center UI (2026-12-30) · [Evidence 1](<https://github.com/google/agents-cli/blob/HEAD/README.md>)
- Codex workflow: **yes** · Codex supported in docs (2026-12-30) · [Evidence 1](<https://github.com/google/agents-cli/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://dev.to/googlecloud/agents-cli-20-alpha-cli-for-coding-agents-command-center-for-humans-1maf>)

### [Hugging Face MCP](<https://github.com/huggingface/hf-mcp-server>)

**What it is:** repo · hosted · Model, dataset and Space discovery and selected HF\-enabled workflows through MCP\.

- **Setup:** Configure documented endpoint/server and scoped account authorization if needed\.
- **Access and cost:** Hub inference/compute/storage charges and model licenses separate\.
- **License:** MIT License
- **Suggested model effort:** Use discovery/read\-only metadata first; do not download large models unless necessary\.
- **Limits / check first:** README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. Verify server permission scope and use least\-privilege credentials\.
- **Tags:** general, MCP and agent integration, agents &amp; integrations, integration, Agents &amp; integrations
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/huggingface/hf-mcp-server>) · [Source 2](<https://github.com/huggingface/hf-mcp-server/blob/main/README.md>) · [Source 3](<https://github.com/huggingface/hf-mcp-server/blob/main/LICENSE>)

### [Kagent](<https://github.com/kagent-dev/kagent>)

**What it is:** repo · both · Create agent workflows in a Kubernetes environment with explicit tool and deployment configuration\.

- **Setup:** Kubernetes\-aware control plane and documented installation, model/tool credentials as needed\.
- **Access and cost:** Public source; cluster, hosting and inference usage can cost\.
- **License:** Apache\-2\.0
- **Suggested model effort:** High
- **Limits / check first:** A complex infrastructure stack is unnecessary for small projects; review agent network and secret access\. Default\-branch commit dated 2026\-12\-30\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/kagent-dev/kagent>) · [Source 2](<https://github.com/kagent-dev/kagent/blob/HEAD/README.md>) · [Source 3](<https://github.com/kagent-dev/kagent/commit/4eee2347b8c06d84dc494120e6cb520021d800c0>)

**Documented capabilities (missing = unknown):**

- Codex workflow: **yes** · README names Codex among supported workflows; exact tool version must be checked\. (2026-12-30) · [Evidence 1](<https://github.com/kagent-dev/kagent/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/jastfan/github-trending/blob/main/archives/2026-12/2026-12-13.md>)

### [LoopForge](<https://github.com/tencent/loopforge>)

**What it is:** repo · both · Coordinate versioned agent/script/human\-gate workflows using isolated review and delivery stages\.

- **Setup:** Self\-host Docker workflow server with compatible installed coding CLIs; review SOP and approval boundaries\.
- **Access and cost:** Free source; model API, agent subscription and host compute separate\.
- **License:** MIT \(upstream README; dependencies separate\)
- **Suggested model effort:** High
- **Limits / check first:** Orchestration can overcomplicate work; human gates remain essential and no quota bypass is implied\. Default\-branch commit dated 2026\-12\-30\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/tencent/loopforge>) · [Source 2](<https://github.com/Tencent/LoopForge>) · [Source 3](<https://github.com/Tencent/LoopForge/blob/HEAD/README.md>) · [Source 4](<https://github.com/Tencent/LoopForge/commit/62081f2d6cfc49402530fa2ad64f6288104e5aef>)

**Documented capabilities (missing = unknown):**

- Codex workflow: **yes** · README lists Codex as an execution CLI and documents self\-hosting\. (2026-12-30) · [Evidence 1](<https://github.com/Tencent/LoopForge/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/jastfan/github-trending/blob/main/archives/2026-12/2026-12-25.md>)

### [MCP Doctor](<https://github.com/chaladshop/mcp-doctor>)

**What it is:** repo · local · Diagnose configured MCP server startup, tool discovery and schema/handshake readiness\.

- **Setup:** Follow Python CLI docs and run only against a reviewed trusted stdio server\.
- **Access and cost:** MIT code; target MCP service may have separate costs\.
- **License:** MIT
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** Launching a server executes its code; readiness is not a security certification\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, dev\-community
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/chaladshop/mcp-doctor>) · [Source 2](<https://github.com/chaladshop/mcp-doctor/blob/HEAD/README.md>) · [Source 3](<https://github.com/chaladshop/mcp-doctor/blob/HEAD/LICENSE>) · [Source 4](<https://dev.to/chaladshop/i-built-6-local-first-mit-agent-skills-mcp-servers-in-pure-python-zero-saas-bloat-36eh>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://dev.to/chaladshop/i-built-6-local-first-mit-agent-skills-mcp-servers-in-pure-python-zero-saas-bloat-36eh>)

### [MCP Inspector](<https://github.com/modelcontextprotocol/inspector>)

**What it is:** repo · local · Inspect and debug MCP tools/resources/prompts and client\-server compatibility\.

- **Setup:** Run the official inspector via npm/npx against an authorized server\.
- **Access and cost:** No model required; server usage may incur service costs\.
- **License:** Mixed transition: Apache\-2\.0 for new/relicensed contributions, MIT for older unconsented contributions, CC\-BY\-4\.0 for documentation excluding specifications\. Review LICENSE for exact scope\.
- **Suggested model effort:** No reasoning needed for repeat tests; Medium to diagnose schema/auth failures\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, MCP and agent integration
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/modelcontextprotocol/inspector>) · [Source 2](<https://github.com/modelcontextprotocol/inspector/blob/main/LICENSE>)

### [MCP reference servers](<https://github.com/modelcontextprotocol/servers>)

**What it is:** repo · local · Reference implementations for connecting an AI agent to capability tools; prefer a vetted specific integration over many generic plugins\.

- **Setup:** Use a selected documented server via MCP client configuration; restrict permissions\.
- **Access and cost:** Repository license applies to code; attached services may have costs\.
- **License:** Mixed transition: Apache\-2\.0 for new/relicensed contributions, MIT for older unconsented contributions, CC\-BY\-4\.0 for documentation excluding specifications\. Review LICENSE for exact scope\.
- **Suggested model effort:** Medium to wire one server; test calls deterministically\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, MCP and agent integration
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/modelcontextprotocol/servers>) · [Source 2](<https://github.com/modelcontextprotocol/servers/blob/main/LICENSE>)

### [NVIDIA Open Computer Agent](<https://github.com/nvidia/noca>)

**What it is:** repo · both · Experiment with a computer\-use agent against isolated target systems for controlled UI and terminal workflows\.

- **Setup:** Install documented target/runtime in a separate environment; check hardware and model service requirements\.
- **Access and cost:** Public source; GPU, model and remote system cost may apply\.
- **License:** Apache\-2\.0
- **Suggested model effort:** Extra High
- **Limits / check first:** Computer control is security\-sensitive and must remain scoped to authorized systems; no independent safety certification\. Default\-branch commit dated 2026\-12\-29\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/nvidia/noca>) · [Source 2](<https://github.com/NVIDIA/NOCA>) · [Source 3](<https://github.com/NVIDIA/NOCA/blob/HEAD/README.md>) · [Source 4](<https://github.com/NVIDIA/NOCA/commit/647b9baf596c96cd6eae829515d32f01ec547674>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/jastfan/github-trending/blob/main/archives/2026-12/2026-12-24.md>)

### [openai\-apps\-sdk\-examples](<https://github.com/openai/openai-apps-sdk-examples>)

**What it is:** repo · hosted · Learn examples of interactive ChatGPT apps using MCP\.

- **Setup:** Follow example\-specific setup and service requirements\.
- **Access and cost:** Public sample code; hosted API/tools may charge
- **License:** MIT
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Example code doesn't establish production security\.
- **Tags:** agents &amp; integrations, hosted, Agents &amp; integrations
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/openai/openai-apps-sdk-examples>) · [Source 2](<https://github.com/openai/openai-apps-sdk-examples/blob/main/README.md>) · [Source 3](<https://github.com/openai/openai-apps-sdk-examples/blob/main/LICENSE>)

### [Playwright MCP](<https://github.com/microsoft/playwright-mcp>)

**What it is:** repo · local · Agent\-facing browser automation server using structured page state, useful in ongoing exploratory UI workflows\.

- **Setup:** Use official scoped npm package @playwright/mcp and documented MCP configuration\.
- **Access and cost:** No separate model API needed by server; agent model and compute costs separate\.
- **License:** Apache License 2\.0
- **Suggested model effort:** Use only for persistent guided exploration; prefer deterministic Playwright/CLI for routine tests\.
- **Limits / check first:** Review a live test page from the user\-facing entry point\.
- **Tags:** general, MCP and agent integration, Creative verification, Testing &amp; performance
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/microsoft/playwright-mcp>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>)

### [rust\-blender\-mcp](<https://github.com/el4cteo/rust-blender-mcp>)

**What it is:** repo · unknown · Expose Blender operations to coding agents through a Rust MCP implementation\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Public repository metadata verified December 30, 2026
- **License:** Apache\-2\.0
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Audit commands/permissions and test the active Blender version\.
- **Tags:** general, Agent integration
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/EL4CTEO/rust-blender-mcp>) · [Source 2](<https://x.com/gyome1_/status/2133629667999449572>)

### [Session Peer](<https://github.com/abruption/session-peer>)

**What it is:** repo · local · Find and message existing local or SSH\-connected coding\-agent sessions through explicit destination selection\.

- **Setup:** Python CLI, optional MCP or relay; local discovery can be used without remote setup\.
- **Access and cost:** Free local CLI; relay infrastructure and host\-agent model costs may apply\.
- **License:** MIT
- **Suggested model effort:** High
- **Limits / check first:** Receipt is not proof another agent read or completed the task; only authorized destinations and retain approvals\. Default\-branch commit dated 2026\-12\-29\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/abruption/session-peer>) · [Source 2](<https://github.com/abruption/session-peer/blob/HEAD/README.md>) · [Source 3](<https://github.com/abruption/session-peer/commit/4daa519ea46ad300ae2583057ecb97cac23cc033>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · README explicitly describes Codex CLI and macOS/Linux local/SSH pairing; read permissions before connecting\. (2026-12-30) · [Evidence 1](<https://github.com/abruption/session-peer/blob/HEAD/README.md>)
- Codex workflow: **yes** · README explicitly describes Codex CLI and macOS/Linux local/SSH pairing; read permissions before connecting\. (2026-12-30) · [Evidence 1](<https://github.com/abruption/session-peer/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/openai/codex/discussions/50547>)

### [Todoist MCP](<https://github.com/todoist/todoist-mcp>)

**What it is:** repo · unknown · Official task\-management integration for controlled list/search and approved updates\.

- **Setup:** Configure supported official endpoint/package with scoped task permission\.
- **Access and cost:** Todoist account plan/service terms apply; no pricing claims\.
- **License:** MIT License
- **Suggested model effort:** No reasoning for routine checks; agent approval for external or destructive actions\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, MCP and agent integration
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/todoist/todoist-mcp>)

### [unity\-agent\-plugin](<https://github.com/unity-technologies/unity-agent-plugin>)

**What it is:** repo · unknown · Connect supported agent tools to Unity editor projects\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Public repository metadata verified December 30, 2026
- **License:** Unity Companion License
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Check editor version, permissions and separate Unity terms\.
- **Tags:** general, Game engines and agent integration
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/Unity-Technologies/unity-agent-plugin>) · [Source 2](<https://x.com/gyome1_/status/2133629667999449572>)

### [unreal\-mcp](<https://github.com/chongdashu/unreal-mcp>)

**What it is:** repo · unknown · Enable natural\-language access to selected Unreal editor operations\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Public repository metadata verified December 30, 2026
- **License:** MIT \(README\)
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Review integration permissions and require compatible Unreal install\.
- **Tags:** general, Game engines and agent integration
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/chongdashu/unreal-mcp>) · [Source 2](<https://x.com/0xmovez/status/2134006314221416458>)

### [Wakeshift](<https://github.com/wakeshift/server>)

**What it is:** repo · both · Relay MCP Events notifications to coding agents that are not continuously subscribed\.

- **Setup:** Use documented Docker Compose setup; connect the runner and configure credentials/events\.
- **Access and cost:** Apache server; hosting and model costs separate\.
- **License:** Apache\-2\.0
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** An event is not authorization for a task; avoid duplicate schedules and narrow the allowed destinations/actions\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, hacker\-news
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/wakeshift/server>) · [Source 2](<https://github.com/wakeshift/server/blob/HEAD/README.md>) · [Source 3](<https://github.com/wakeshift/server/blob/HEAD/LICENSE>) · [Source 4](<https://news.ycombinator.com/item?id=50634239>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · Docker Desktop macOS instructions (2026-12-30) · [Evidence 1](<https://github.com/wakeshift/server/blob/HEAD/README.md>)
- Codex workflow: **yes** · Codex connector documented (2026-12-30) · [Evidence 1](<https://github.com/wakeshift/server/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://news.ycombinator.com/item?id=50634239>)

## AI models &amp; inference

### [Accelerate](<https://github.com/huggingface/accelerate>)

**What it is:** repo · local · Simpler PyTorch distributed/device\-aware training and large\-model loading across compatible hardware\.

- **Setup:** Python package, run configuration wizard or programmatic Accelerator, version\-match hardware backend\.
- **Access and cost:** Free code; actual local/multi\-GPU or cloud hardware may cost\.
- **License:** Apache\-2\.0\.
- **Suggested model effort:** High
- **Limits / check first:** Forum reports show device\-placement failures are model/backend\-specific; verify tensor placement and reproducibility\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/huggingface/accelerate>) · [Source 2](<https://github.com/huggingface/accelerate/blob/HEAD/README.md>) · [Source 3](<https://github.com/huggingface/accelerate/blob/HEAD/LICENSE>) · [Source 4](<https://huggingface.co/docs/accelerate/index>) · [Source 5](<https://discuss.huggingface.co/t/multi-gpu-inference-llama-3-2-vision-with-qlora/150685>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://discuss.huggingface.co/t/multi-gpu-inference-llama-3-2-vision-with-qlora/150685>)

### [aot\-llm](<https://github.com/p10node/aot-llm>)

**What it is:** repo · local · Compile a supported GGUF model into a native binary or C library\.

- **Setup:** Use documented Rust 1\.98\+ toolchain and supported architectures; optional Apple Metal backend\.
- **Access and cost:** Apache compiler; source model license and hardware separate\.
- **License:** Apache\-2\.0
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** Experimental compiler; compiled weights and memory are still substantial; performance claims untested\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, hacker\-news
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/p10node/aot-llm>) · [Source 2](<https://github.com/p10node/aot-llm/blob/HEAD/README.md>) · [Source 3](<https://github.com/p10node/aot-llm/blob/HEAD/LICENSE-APACHE>) · [Source 4](<https://news.ycombinator.com/item?id=50886364>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · Apple Metal backend documented (2026-12-30) · [Evidence 1](<https://github.com/p10node/aot-llm/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://news.ycombinator.com/item?id=50886364>)

### [Axolotl](<https://github.com/axolotl-ai-cloud/axolotl>)

**What it is:** repo · local · Config\-driven model post\-training for reusable LoRA/SFT runs and model experimentation with explicit settings\.

- **Setup:** Python/CUDA stack and YAML training configuration; start with documented small training job\.
- **Access and cost:** Free repository code; GPU and model/dataset access costs separate\.
- **License:** Apache\-2\.0\.
- **Suggested model effort:** High
- **Limits / check first:** Environment version pinning, data permission and held\-out eval needed; avoid training large models by default\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/axolotl-ai-cloud/axolotl>) · [Source 2](<https://github.com/axolotl-ai-cloud/axolotl/blob/HEAD/README.md>) · [Source 3](<https://github.com/axolotl-ai-cloud/axolotl/blob/HEAD/LICENSE>) · [Source 4](<https://huggingface.co/docs/hub/jobs-training>)

### [bitsandbytes](<https://github.com/bitsandbytes-foundation/bitsandbytes>)

**What it is:** repo · local · Quantized model loading and memory\-efficient optimizer operations for supported model/hardware platforms\.

- **Setup:** Install compatible library/PyTorch backend and choose 4/8\-bit mode; verify supported device\.
- **Access and cost:** Free source/local runtime; model licensing and hardware needs separate\.
- **License:** MIT\.
- **Suggested model effort:** High
- **Limits / check first:** Quantization changes accuracy/numerics; some backend combos are unsupported, especially on constrained Macs\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/bitsandbytes-foundation/bitsandbytes>) · [Source 2](<https://github.com/bitsandbytes-foundation/bitsandbytes/blob/HEAD/README.md>) · [Source 3](<https://github.com/bitsandbytes-foundation/bitsandbytes/blob/HEAD/LICENSE>) · [Source 4](<https://huggingface.co/docs/transformers/en/quantization/selecting>) · [Source 5](<https://huggingface.co/blog/diffusers-quantization>)

### [Candle](<https://github.com/huggingface/candle>)

**What it is:** repo · local · Rust ML framework for native compact inference applications, embeddings and selected browser/WASM demos\.

- **Setup:** Rust/Cargo, select supported model/CPU/CUDA/Metal feature or WASM demo\.
- **Access and cost:** Free local library; model weights and compute separate\.
- **License:** MIT or Apache\-2\.0 dual license per repo\.
- **Suggested model effort:** High
- **Limits / check first:** Model/operator coverage and accelerator features vary; test target model and platform\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/huggingface/candle>) · [Source 2](<https://github.com/huggingface/candle/blob/HEAD/README.md>) · [Source 3](<https://github.com/huggingface/candle/blob/HEAD/LICENSE-MIT>) · [Source 4](<https://huggingface.co/docs/transformers/community_integrations/candle>) · [Source 5](<https://huggingface.co/blog/santiagomed/building-a-rag-cli-application-application>) · [Source 6](<https://github.com/huggingface/candle/blob/HEAD/LICENSE-APACHE>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · MIT/Apache\-2\.0 code supports local inference; model license separate\. (2026-12-30) · [Evidence 1](<https://github.com/huggingface/candle/blob/HEAD/README.md>)
- Browser-based: **yes** · Rust WASM browser model demos explicitly documented\. (2026-12-30) · [Evidence 1](<https://github.com/huggingface/candle/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://huggingface.co/docs/transformers/community_integrations/candle>)

### [Chat UI](<https://github.com/huggingface/chat-ui>)

**What it is:** repo · unknown · Build a web interface for compatible chat\-completion APIs\.

- **Setup:** Configure supported chat backend and deployment dependencies\.
- **Access and cost:** Public repository; check model licenses, hosting/hardware and optional provider fees before use\.
- **License:** Apache\-2\.0
- **Suggested model effort:** High
- **Limits / check first:** README and unarchived public repository verified; no installation or independent runtime benchmark\. Community discussion is discovery evidence, not a product\-quality endorsement\.
- **Tags:** community\-discovery, reddit, public repository
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/huggingface/chat-ui>) · [Source 2](<https://github.com/huggingface/chat-ui/blob/main/README.md>) · [Source 3](<https://github.com/huggingface/chat-ui/blob/main/LICENSE>) · [Source 4](<https://www.reddit.com/r/LocalLLaMA/comments/1oclug7>)

**Documented capabilities (missing = unknown):**

- Browser-based: **yes** · README describes connecting through browser\. (2026-12-30) · [Evidence 1](<https://github.com/huggingface/chat-ui/blob/main/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://www.reddit.com/r/LocalLLaMA/comments/1oclug7>)

### [ExLlamaV3](<https://github.com/turboderp-org/exllamav3>)

**What it is:** repo · local · Run quantized EXL3 models with a GPU inference library\.

- **Setup:** Check GPU support and model format; use supported backend\.
- **Access and cost:** Public repository; check model licenses, hosting/hardware and optional provider fees before use\.
- **License:** MIT
- **Suggested model effort:** High
- **Limits / check first:** GPU\-specific acceleration; documented NVIDIA/AMD support, not generic Mac inference\. Community discussion is discovery evidence, not a product\-quality endorsement\.
- **Tags:** community\-discovery, reddit, public repository
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/turboderp-org/exllamav3>) · [Source 2](<https://github.com/turboderp-org/exllamav3/blob/master/README.md>) · [Source 3](<https://github.com/turboderp-org/exllamav3/blob/master/LICENSE>) · [Source 4](<https://www.reddit.com/r/LocalLLaMA/comments/1x0ye23>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://www.reddit.com/r/LocalLLaMA/comments/1x0ye23>)

### [Flashbang](<https://github.com/stuartriffle/flashbang>)

**What it is:** repo · local · Inspect inference timing and resource bottlenecks with a local server and telemetry dashboard\.

- **Setup:** Use the documented platform build/installer; verify supported GPUs/weights\.
- **Access and cost:** Public repository; check model licenses, hosting/hardware and optional provider fees before use\.
- **License:** MIT
- **Suggested model effort:** High
- **Limits / check first:** CUDA and supported hardware required for Windows\. Project author performance claims untested\. Community discussion is discovery evidence, not a product\-quality endorsement\.
- **Tags:** community\-discovery, reddit, public repository
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/stuartriffle/flashbang>) · [Source 2](<https://github.com/StuartRiffle/Flashbang>) · [Source 3](<https://github.com/StuartRiffle/Flashbang/blob/main/README.md>) · [Source 4](<https://github.com/StuartRiffle/Flashbang/blob/main/LICENSE>) · [Source 5](<https://www.reddit.com/r/LocalLLaMA/comments/1ygs31b>)

**Documented capabilities (missing = unknown):**

- Browser-based: **yes** · README documents local telemetry dashboard\. (2026-12-30) · [Evidence 1](<https://github.com/StuartRiffle/Flashbang/blob/main/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://www.reddit.com/r/LocalLLaMA/comments/1ygs31b>)

### [Hugging Face Hub SDK](<https://github.com/huggingface/huggingface_hub>)

**What it is:** repo · both · Manage model/dataset revisions, selective downloads and local caches programmatically without handling giant artifacts manually\.

- **Setup:** Python SDK or hf CLI; public access or scoped token only when needed; pin revision/select files\.
- **Access and cost:** Free SDK/public downloads subject to conditions; hosted Jobs, endpoint or storage plans may cost\.
- **License:** Apache\-2\.0 code; repository contents individually licensed\.
- **Suggested model effort:** Medium
- **Limits / check first:** Gated repos require authorized access; use minimal tokens and avoid downloading entire catalogs\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/huggingface/huggingface_hub>) · [Source 2](<https://github.com/huggingface/huggingface_hub/blob/HEAD/README.md>) · [Source 3](<https://github.com/huggingface/huggingface_hub/blob/HEAD/LICENSE>) · [Source 4](<https://huggingface.co/docs/hub/models-downloading>) · [Source 5](<https://huggingface.co/docs/huggingface_hub/index>)

### [Jan](<https://github.com/janhq/jan>)

**What it is:** repo · local · Run a desktop chat client for local and supported remote models\.

- **Setup:** Install desktop app and download compatible model\.
- **Access and cost:** Public repository; check model licenses, hosting/hardware and optional provider fees before use\.
- **License:** Apache\-2\.0 repository\.
- **Suggested model effort:** High
- **Limits / check first:** README and unarchived public repository verified; no installation or independent runtime benchmark\. Community discussion is discovery evidence, not a product\-quality endorsement\. Limits depend on memory, model terms and provider selection; local mode is distinct from optional remote chat\.
- **Tags:** community\-discovery, reddit, public repository, Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/janhq/jan>) · [Source 2](<https://github.com/janhq/jan/blob/main/README.md>) · [Source 3](<https://github.com/janhq/jan/blob/main/LICENSE>) · [Source 4](<https://www.reddit.com/r/LocalLLaMA/comments/1t7vp9v>) · [Source 5](<https://github.com/janhq/jan/blob/HEAD/README.md>) · [Source 6](<https://github.com/janhq/jan/blob/HEAD/LICENSE>) · [Source 7](<https://huggingface.co/docs/hub/main/local-apps>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · Apache\-licensed desktop application can run downloaded models locally\. (2026-12-30) · [Evidence 1](<https://github.com/janhq/jan/blob/HEAD/README.md>)
- Offline use: **yes** · Hub local\-apps guide documents offline operation; remote providers are optional\. (2026-12-30) · [Evidence 1](<https://github.com/janhq/jan/blob/HEAD/README.md>) · [Evidence 2](<https://huggingface.co/docs/hub/main/local-apps>)
- Mac compatibility: **yes** · README platform table includes macOS\. macOS 13\.6\+ minimum documented\. (2026-12-30) · [Evidence 1](<https://github.com/janhq/jan/blob/main/README.md>) · [Evidence 2](<https://github.com/janhq/jan/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://www.reddit.com/r/LocalLLaMA/comments/1t7vp9v>)

### [KoboldCpp](<https://github.com/lostruins/koboldcpp>)

**What it is:** repo · local · Serve GGUF models with a standalone inference package and web interface\.

- **Setup:** Download appropriate platform executable and GGUF weights\.
- **Access and cost:** Public repository; check model licenses, hosting/hardware and optional provider fees before use\.
- **License:** See repository license text
- **Suggested model effort:** High
- **Limits / check first:** README and unarchived public repository verified; no installation or independent runtime benchmark\. Community discussion is discovery evidence, not a product\-quality endorsement\.
- **Tags:** community\-discovery, reddit, public repository
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/lostruins/koboldcpp>) · [Source 2](<https://github.com/LostRuins/koboldcpp>) · [Source 3](<https://github.com/LostRuins/koboldcpp/blob/concedo/README.md>) · [Source 4](<https://www.reddit.com/r/LocalLLaMA/comments/1oclug7>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · README explicitly describes free local model software\. (2026-12-30) · [Evidence 1](<https://github.com/LostRuins/koboldcpp/blob/concedo/README.md>)
- Offline use: **yes** · Local GGUF execution on the user's own computer; initialize weights first\. (2026-12-30) · [Evidence 1](<https://github.com/LostRuins/koboldcpp/blob/concedo/README.md>)
- Mac compatibility: **yes** · README lists macOS executables\. (2026-12-30) · [Evidence 1](<https://github.com/LostRuins/koboldcpp/blob/concedo/README.md>)
- Browser-based: **yes** · README directs user to local browser interface\. (2026-12-30) · [Evidence 1](<https://github.com/LostRuins/koboldcpp/blob/concedo/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://www.reddit.com/r/LocalLLaMA/comments/1oclug7>)

### [KTransformers](<https://github.com/kvcache-ai/ktransformers>)

**What it is:** repo · local · Experiment with heterogeneous inference and model\-specific optimizations\.

- **Setup:** Follow GPU/CPU environment requirements and supported model list\.
- **Access and cost:** Public repository; check model licenses, hosting/hardware and optional provider fees before use\.
- **License:** Apache\-2\.0
- **Suggested model effort:** High
- **Limits / check first:** README and unarchived public repository verified; no installation or independent runtime benchmark\. Community discussion is discovery evidence, not a product\-quality endorsement\.
- **Tags:** community\-discovery, reddit, public repository
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/kvcache-ai/ktransformers>) · [Source 2](<https://github.com/kvcache-ai/ktransformers/blob/main/README.md>) · [Source 3](<https://github.com/kvcache-ai/ktransformers/blob/main/LICENSE>) · [Source 4](<https://www.reddit.com/r/LocalLLaMA/comments/1oclug7>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://www.reddit.com/r/LocalLLaMA/comments/1oclug7>)

### [LibreChat](<https://github.com/librechat-ai/librechat>)

**What it is:** repo · local · Run a self\-hosted chat interface across multiple supported model providers\.

- **Setup:** Use the documented deployment and configure credentials for chosen providers\.
- **Access and cost:** Public repository; check model licenses, hosting/hardware and optional provider fees before use\.
- **License:** MIT
- **Suggested model effort:** High
- **Limits / check first:** README and unarchived public repository verified; no installation or independent runtime benchmark\. Community discussion is discovery evidence, not a product\-quality endorsement\.
- **Tags:** community\-discovery, reddit, public repository
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/librechat-ai/librechat>) · [Source 2](<https://github.com/LibreChat-AI/LibreChat>) · [Source 3](<https://github.com/LibreChat-AI/LibreChat/blob/main/README.md>) · [Source 4](<https://github.com/LibreChat-AI/LibreChat/blob/main/LICENSE>) · [Source 5](<https://www.reddit.com/r/LocalLLaMA/comments/1oclug7>)

**Documented capabilities (missing = unknown):**

- Browser-based: **yes** · README documents browser\-based user and admin UI\. (2026-12-30) · [Evidence 1](<https://github.com/LibreChat-AI/LibreChat/blob/main/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://www.reddit.com/r/LocalLLaMA/comments/1oclug7>)

### [Llama Runner](<https://github.com/merlinwarage/llama-runner>)

**What it is:** repo · local · Manage local llama\.cpp configurations and experiments\.

- **Setup:** Follow documented builds and compatible inference binaries\.
- **Access and cost:** Public repository; check model licenses, hosting/hardware and optional provider fees before use\.
- **License:** MIT
- **Suggested model effort:** High
- **Limits / check first:** Windows and Python 3\.10\+ only per current README\. Community discussion is discovery evidence, not a product\-quality endorsement\.
- **Tags:** community\-discovery, reddit, public repository
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/merlinwarage/llama-runner>) · [Source 2](<https://github.com/merlinwarage/Llama-Runner>) · [Source 3](<https://github.com/merlinwarage/Llama-Runner/blob/main/README.md>) · [Source 4](<https://github.com/merlinwarage/Llama-Runner/blob/main/LICENSE>) · [Source 5](<https://www.reddit.com/r/LocalLLaMA/comments/1ygs31b>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://www.reddit.com/r/LocalLLaMA/comments/1ygs31b>)

### [llama\.cpp](<https://github.com/ggml-org/llama.cpp>)

**What it is:** repo · local · Local inference for story drafts, game dialogue, caption cleanup and lightweight assistant services\.

- **Setup:** Build/download binary; use a suitable GGUF; Metal on Apple Silicon\.
- **Access and cost:** Free local; optional externally hosted service costs\.
- **License:** MIT code; GGUF model license varies\.
- **Suggested model effort:** Medium
- **Limits / check first:** Large models still need memory; verify every model's terms\.
- **Tags:** general, Text &amp; scripting, Local models and inference
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/ggml-org/llama.cpp>) · [Source 2](<https://github.com/ggml-org/llama.cpp/blob/HEAD/README.md>) · [Source 3](<https://github.com/ggml-org/llama.cpp/blob/HEAD/LICENSE>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · Direct local inference from model files; software MIT, weights separate\. (2026-12-30) · [Evidence 1](<https://github.com/ggml-org/llama.cpp/blob/HEAD/README.md>)

### [LlamaC](<https://github.com/merlinwarage/llamac>)

**What it is:** repo · unknown · Use a compact Windows chat application for local model endpoints and local document reading\.

- **Setup:** Portable Windows executable; connect supported model server\.
- **Access and cost:** Public repository; check model licenses, hosting/hardware and optional provider fees before use\.
- **License:** MIT
- **Suggested model effort:** High
- **Limits / check first:** Windows 10/11; December Reddit post described Vellium but current repository documents LlamaC\. Community discussion is discovery evidence, not a product\-quality endorsement\.
- **Tags:** community\-discovery, reddit, public repository
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/merlinwarage/llamac>) · [Source 2](<https://github.com/merlinwarage/LlamaC>) · [Source 3](<https://github.com/merlinwarage/LlamaC/blob/main/README.md>) · [Source 4](<https://github.com/merlinwarage/LlamaC/blob/main/LICENSE>) · [Source 5](<https://www.reddit.com/r/LocalLLaMA/comments/1ygs31b>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://www.reddit.com/r/LocalLLaMA/comments/1ygs31b>)

### [LLM Compressor](<https://github.com/vllm-project/llm-compressor>)

**What it is:** repo · local · Compress and quantize supported LLM checkpoints for vLLM deployment with explicit reproducible calibration settings\.

- **Setup:** Python/GPU package, model and representative calibration dataset; evaluate before deployment\.
- **Access and cost:** Free source; model weights and GPU compute separate\.
- **License:** Apache\-2\.0\.
- **Suggested model effort:** High
- **Limits / check first:** Quantization can degrade task quality; hardware and kernel support must be verified\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/vllm-project/llm-compressor>) · [Source 2](<https://github.com/vllm-project/llm-compressor/blob/HEAD/README.md>) · [Source 3](<https://github.com/vllm-project/llm-compressor/blob/HEAD/LICENSE>) · [Source 4](<https://huggingface.co/neuralmagic>) · [Source 5](<https://huggingface.co/context-labs/neuralmagic-llama-3.1-8b-instruct-FP8>)

### [LobeHub](<https://github.com/lobehub/lobehub>)

**What it is:** repo · unknown · Run a configurable conversational interface with integrations for LLMs\.

- **Setup:** Follow repo's current self\-host setup; connect provider\.
- **Access and cost:** Public repository; check model licenses, hosting/hardware and optional provider fees before use\.
- **License:** LobeHub Community License \(commercial derivative restrictions\)
- **Suggested model effort:** High
- **Limits / check first:** Community license adds commercial derivative\-work restrictions\. Community discussion is discovery evidence, not a product\-quality endorsement\.
- **Tags:** community\-discovery, reddit, public repository
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/lobehub/lobehub>) · [Source 2](<https://github.com/lobehub/lobehub/blob/canary/README.md>) · [Source 3](<https://github.com/lobehub/lobehub/blob/canary/LICENSE>) · [Source 4](<https://www.reddit.com/r/LocalLLaMA/comments/1oclug7>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://www.reddit.com/r/LocalLLaMA/comments/1oclug7>)

### [Magnitude](<https://github.com/magnitudedev/magnitude>)

**What it is:** repo · local · Explore an inference engine that shares model storage and computation across available memory resources\.

- **Setup:** Use supported install and a compatible local model; inspect RAM, GPU and disk requirements\.
- **Access and cost:** Public source; model weights and hardware requirements vary, no guaranteed free performance\.
- **License:** Apache\-2\.0
- **Suggested model effort:** High
- **Limits / check first:** Publisher claims about large\-model capacity are not speed guarantees\. Mac memory and storage trade\-offs need real benchmarks\. Default\-branch commit dated 2026\-12\-29\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/magnitudedev/magnitude>) · [Source 2](<https://github.com/magnitudedev/magnitude/blob/HEAD/README.md>) · [Source 3](<https://github.com/magnitudedev/magnitude/commit/0e9dec6e669cc40cbce0b1eea014e5f7d735b6fe>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · README describes Apple Silicon/Mac\-compatible local install\. (2026-12-30) · [Evidence 1](<https://github.com/magnitudedev/magnitude/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/jastfan/github-trending/blob/main/archives/2026-12/2026-12-13.md>)

### [mistral\.rs](<https://github.com/ericlbuehler/mistral.rs>)

**What it is:** repo · local · Run accelerated inference in Rust through a server or embedded interface\.

- **Setup:** Use binaries/build directions and compatible weights\.
- **Access and cost:** Public repository; check model licenses, hosting/hardware and optional provider fees before use\.
- **License:** MIT
- **Suggested model effort:** High
- **Limits / check first:** README and unarchived public repository verified; no installation or independent runtime benchmark\. Community discussion is discovery evidence, not a product\-quality endorsement\.
- **Tags:** community\-discovery, reddit, public repository
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/ericlbuehler/mistral.rs>) · [Source 2](<https://github.com/EricLBuehler/mistral.rs>) · [Source 3](<https://github.com/EricLBuehler/mistral.rs/blob/master/README.md>) · [Source 4](<https://github.com/EricLBuehler/mistral.rs/blob/master/LICENSE>) · [Source 5](<https://www.reddit.com/r/LocalLLaMA/comments/1oclug7>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · README documents macOS installation\. (2026-12-30) · [Evidence 1](<https://github.com/EricLBuehler/mistral.rs/blob/master/README.md>)
- Browser-based: **yes** · README has Chat in Your Browser section\. (2026-12-30) · [Evidence 1](<https://github.com/EricLBuehler/mistral.rs/blob/master/README.md>)
- Codex workflow: **yes** · README has explicit Codex endpoint configuration\. (2026-12-30) · [Evidence 1](<https://github.com/EricLBuehler/mistral.rs/blob/master/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://www.reddit.com/r/LocalLLaMA/comments/1oclug7>)

### [MLC LLM](<https://github.com/mlc-ai/mlc-llm>)

**What it is:** repo · local · Compile and deploy supported LLMs across several device platforms using ML compiler/runtime tooling\.

- **Setup:** Install platform\-specific MLC CLI/runtime, compatible compiled model configuration or conversion tools\.
- **Access and cost:** Free local runtime; model terms and hardware costs separate\.
- **License:** Apache\-2\.0\.
- **Suggested model effort:** High
- **Limits / check first:** Compilation support, quantization and platform backends are model\-specific; verify artifacts\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/mlc-ai/mlc-llm>) · [Source 2](<https://github.com/mlc-ai/mlc-llm/blob/HEAD/README.md>) · [Source 3](<https://github.com/mlc-ai/mlc-llm/blob/HEAD/LICENSE>) · [Source 4](<https://huggingface.co/mlc-ai/Qwen3-8B-q4f16_1-MLC>)

### [MLX](<https://github.com/ml-explore/mlx>)

**What it is:** repo · local · Apple Silicon\-focused array and neural network framework used by lightweight local text, image and audio pipelines\.

- **Setup:** Install Python MLX on supported Mac; choose a model\-specific MLX implementation\.
- **Access and cost:** Free library and local computation\.
- **License:** MIT\.
- **Suggested model effort:** High
- **Limits / check first:** Framework is not itself a creative model; hardware and converted model support determine quality and speed\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/ml-explore/mlx>) · [Source 2](<https://github.com/ml-explore/mlx/blob/HEAD/README.md>) · [Source 3](<https://github.com/ml-explore/mlx/blob/HEAD/LICENSE>) · [Source 4](<https://huggingface.co/docs/hub/main/local-apps>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · MIT\-licensed native framework runs locally\. (2026-12-30) · [Evidence 1](<https://github.com/ml-explore/mlx/blob/HEAD/README.md>)
- Mac compatibility: **yes** · Apple Silicon macOS installation documented\. (2026-12-30) · [Evidence 1](<https://github.com/ml-explore/mlx/blob/HEAD/README.md>)

### [MLX\-LM](<https://github.com/ml-explore/mlx-lm>)

**What it is:** repo · local · Apple Silicon\-native text generation and LoRA experiments for creative scripts and local assistants\.

- **Setup:** Python \+ MLX, compatible Hugging Face model; macOS required\.
- **Access and cost:** Free local; weights cost storage/compute\.
- **License:** MIT code; model terms separate\.
- **Suggested model effort:** Medium
- **Limits / check first:** Apple Silicon only; choose quantized models within unified memory\.
- **Tags:** general, Text &amp; scripting, Local models and inference
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/ml-explore/mlx-lm>) · [Source 2](<https://github.com/ml-explore/mlx-lm/blob/HEAD/README.md>) · [Source 3](<https://github.com/ml-explore/mlx-lm/blob/HEAD/LICENSE>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · MIT package generates locally; model licenses and memory separate\. (2026-12-30) · [Evidence 1](<https://github.com/ml-explore/mlx-lm/blob/HEAD/README.md>)
- Mac compatibility: **yes** · Designed for Apple silicon; memory limits apply\. (2026-12-30) · [Evidence 1](<https://github.com/ml-explore/mlx-lm/blob/HEAD/README.md>)

### [MS\-SWIFT 5](<https://github.com/modelscope/ms-swift>)

**What it is:** repo · both · Unified training workflows for adapting multimodal or language models, reusable data/reward/sampling components and agent training\.

- **Setup:** Python and suitable model/training backend; configure a bounded SFT or LoRA run before scaling; remote clusters optional\.
- **Access and cost:** Apache source free; local GPU/training costs or explicitly paid remote service\.
- **License:** Apache\-2\.0 code; datasets/checkpoints under separate terms\.
- **Suggested model effort:** High
- **Limits / check first:** Research training pipelines demand careful data permission, metrics and infrastructure; not automatically faster or better\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/modelscope/ms-swift>) · [Source 2](<https://github.com/modelscope/ms-swift/blob/HEAD/README.md>) · [Source 3](<https://github.com/modelscope/ms-swift/blob/HEAD/LICENSE>) · [Source 4](<https://huggingface.co/blog/tastelikefeet/ms-swift-50-a-training-framework-for-speed-and-age>)

### [Ollama](<https://github.com/ollama/ollama>)

**What it is:** repo · both · Convenient local model lifecycle and inference interface for applications\.

- **Setup:** Install official runtime and download a selected compatible model\.
- **Access and cost:** Model license, local storage/hardware and optional service pricing separate\.
- **License:** MIT License
- **Suggested model effort:** Small quantized model first; no need for frontier model for simple offline extraction\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Local models and inference
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/ollama/ollama>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) · [Source 3](<https://github.com/ollama/ollama/blob/HEAD/README.md>) · [Source 4](<https://docs.ollama.com/integrations/codex>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · Local runtime available under MIT; model terms and hardware separate\. (2026-12-30) · [Evidence 1](<https://github.com/ollama/ollama/blob/HEAD/README.md>)
- Mac compatibility: **yes** · Native macOS installer described\. (2026-12-30) · [Evidence 1](<https://github.com/ollama/ollama/blob/HEAD/README.md>)
- Codex workflow: **yes** · Maintainer documents using Codex CLI with Ollama; model weights and API path separate\. (2026-12-30) · [Evidence 1](<https://docs.ollama.com/integrations/codex>)

### [ONNX Runtime](<https://github.com/microsoft/onnxruntime>)

**What it is:** repo · local · Run exported ONNX graphs on supported CPUs, GPUs, mobile or browser execution providers\.

- **Setup:** Install platform/runtime package and validated ONNX model; choose provider; compare output against reference\.
- **Access and cost:** Free runtime; models and hardware separately licensed/costed\.
- **License:** MIT\.
- **Suggested model effort:** High
- **Limits / check first:** Not all operations/accelerators supported on each platform; format export validation essential\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/microsoft/onnxruntime>) · [Source 2](<https://github.com/microsoft/onnxruntime/blob/HEAD/README.md>) · [Source 3](<https://github.com/microsoft/onnxruntime/blob/HEAD/LICENSE>) · [Source 4](<https://huggingface.co/docs/transformers.js/main/en/guides/webgpu>)

### [Open WebUI](<https://github.com/open-webui/open-webui>)

**What it is:** repo · local · Host a browser interface for local or remote models, chats and tools\.

- **Setup:** Deploy using documented Docker setup or package; connect an inference provider\.
- **Access and cost:** Public repository; check model licenses, hosting/hardware and optional provider fees before use\.
- **License:** Open WebUI License \(custom branding terms\)
- **Suggested model effort:** High
- **Limits / check first:** Custom Open WebUI license includes branding conditions; not plain BSD\. Community discussion is discovery evidence, not a product\-quality endorsement\.
- **Tags:** community\-discovery, reddit, public repository
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/open-webui/open-webui>) · [Source 2](<https://github.com/open-webui/open-webui/blob/main/README.md>) · [Source 3](<https://github.com/open-webui/open-webui/blob/main/LICENSE>) · [Source 4](<https://www.reddit.com/r/LocalLLaMA/comments/1oclug7>)

**Documented capabilities (missing = unknown):**

- Offline use: **yes** · README documents entirely offline use with local models; cloud APIs require network\. (2026-12-30) · [Evidence 1](<https://github.com/open-webui/open-webui/blob/main/README.md>)
- Mac compatibility: **yes** · README documents macOS setup\. (2026-12-30) · [Evidence 1](<https://github.com/open-webui/open-webui/blob/main/README.md>)
- Browser-based: **yes** · README documents self\-hosted web platform\. (2026-12-30) · [Evidence 1](<https://github.com/open-webui/open-webui/blob/main/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://www.reddit.com/r/LocalLLaMA/comments/1oclug7>)

### [Optimum ONNX](<https://github.com/huggingface/optimum-onnx>)

**What it is:** repo · local · Export and optimize supported transformer models for ONNX Runtime delivery and smaller deployment stacks\.

- **Setup:** Python ONNX extras, compatible model, target opset/runtime; test exported model on target device\.
- **Access and cost:** Free local code; runtime/hardware and model terms separate\.
- **License:** Apache\-2\.0\.
- **Suggested model effort:** High
- **Limits / check first:** Unsupported operations, numerical changes and provider mismatches require comparison with original model\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/huggingface/optimum-onnx>) · [Source 2](<https://github.com/huggingface/optimum-onnx/blob/HEAD/README.md>) · [Source 3](<https://github.com/huggingface/optimum-onnx/blob/HEAD/LICENSE>) · [Source 4](<https://huggingface.co/docs/optimum-onnx/index>)

### [oterm](<https://github.com/ggozad/oterm>)

**What it is:** repo · local · Access Ollama locally through a terminal interface\.

- **Setup:** Install terminal client; run Ollama endpoint\.
- **Access and cost:** Public repository; check model licenses, hosting/hardware and optional provider fees before use\.
- **License:** MIT
- **Suggested model effort:** High
- **Limits / check first:** README and unarchived public repository verified; no installation or independent runtime benchmark\. Community discussion is discovery evidence, not a product\-quality endorsement\.
- **Tags:** community\-discovery, reddit, public repository
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/ggozad/oterm>) · [Source 2](<https://github.com/ggozad/oterm/blob/main/README.md>) · [Source 3](<https://github.com/ggozad/oterm/blob/main/LICENSE>) · [Source 4](<https://www.reddit.com/r/LocalLLaMA/comments/1oclug7>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://www.reddit.com/r/LocalLLaMA/comments/1oclug7>)

### [OvertChat](<https://github.com/yoloyash/overtchat>)

**What it is:** repo · local · Self\-host an interface combining local chat, speech and agent control\.

- **Setup:** Review repository requirements and isolate execution permissions\.
- **Access and cost:** Public repository; check model licenses, hosting/hardware and optional provider fees before use\.
- **License:** MIT
- **Suggested model effort:** High
- **Limits / check first:** README and unarchived public repository verified; no installation or independent runtime benchmark\. Community discussion is discovery evidence, not a product\-quality endorsement\.
- **Tags:** community\-discovery, reddit, public repository
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/yoloyash/overtchat>) · [Source 2](<https://github.com/yoloyash/overtchat/blob/main/README.md>) · [Source 3](<https://github.com/yoloyash/overtchat/blob/main/LICENSE>) · [Source 4](<https://www.reddit.com/r/LocalLLaMA/comments/1wgcpww>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · README lists direct macOS client\. (2026-12-30) · [Evidence 1](<https://github.com/yoloyash/overtchat/blob/main/README.md>)
- Browser-based: **yes** · README includes Web client\. (2026-12-30) · [Evidence 1](<https://github.com/yoloyash/overtchat/blob/main/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://www.reddit.com/r/LocalLLaMA/comments/1wgcpww>)

### [Parllama](<https://github.com/paulrobello/parllama>)

**What it is:** repo · local · Manage and chat with Ollama models from a TUI\.

- **Setup:** Install TUI; connect Ollama API\.
- **Access and cost:** Public repository; check model licenses, hosting/hardware and optional provider fees before use\.
- **License:** MIT
- **Suggested model effort:** High
- **Limits / check first:** README and unarchived public repository verified; no installation or independent runtime benchmark\. Community discussion is discovery evidence, not a product\-quality endorsement\.
- **Tags:** community\-discovery, reddit, public repository
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/paulrobello/parllama>) · [Source 2](<https://github.com/paulrobello/parllama/blob/main/README.md>) · [Source 3](<https://github.com/paulrobello/parllama/blob/main/LICENSE>) · [Source 4](<https://www.reddit.com/r/LocalLLaMA/comments/1oclug7>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · README documents native macOS support\. (2026-12-30) · [Evidence 1](<https://github.com/paulrobello/parllama/blob/main/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://www.reddit.com/r/LocalLLaMA/comments/1oclug7>)

### [PEFT](<https://github.com/huggingface/peft>)

**What it is:** repo · local · Parameter\-efficient model adaptation with LoRA and other small trainable adapters instead of full\-weight updates\.

- **Setup:** Install Python library and compatible base model; train, save, reload adapter and compare fresh output\.
- **Access and cost:** Free code; base weights and training hardware terms/cost separate\.
- **License:** Apache\-2\.0\.
- **Suggested model effort:** High
- **Limits / check first:** Merging adapter/quantization versions has reported numerical pitfalls; verify trained and merged artifacts separately\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/huggingface/peft>) · [Source 2](<https://github.com/huggingface/peft/blob/HEAD/README.md>) · [Source 3](<https://github.com/huggingface/peft/blob/HEAD/LICENSE>) · [Source 4](<https://huggingface.co/docs/peft/index>) · [Source 5](<https://discuss.huggingface.co/t/five-more-measured-notes-for-peft-with-runnable-checks/192375>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://discuss.huggingface.co/t/five-more-measured-notes-for-peft-with-runnable-checks/192375>)

### [Safetensors](<https://github.com/huggingface/safetensors>)

**What it is:** repo · local · Tensor checkpoint serialization with format parsing that avoids arbitrary pickle code execution; useful for handling trusted downloaded weights\.

- **Setup:** Python/Rust bindings, check exact revision and inspect tensor names/shapes before conversion\.
- **Access and cost:** Free library; checkpoint storage/download may vary\.
- **License:** Apache\-2\.0\.
- **Suggested model effort:** Medium
- **Limits / check first:** Format safety is not a proof the model, accompanying code or contents are trustworthy; verify provenance and licenses\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/huggingface/safetensors>) · [Source 2](<https://github.com/huggingface/safetensors/blob/HEAD/README.md>) · [Source 3](<https://github.com/huggingface/safetensors/blob/HEAD/LICENSE>) · [Source 4](<https://huggingface.co/docs/safetensors/index>)

### [Sentence Transformers](<https://github.com/huggingface/sentence-transformers>)

**What it is:** repo · local · Embeddings and reranking for semantic search, similarity, and RAG pipelines\.

- **Setup:** Install package and choose a supported embedding/reranking model\.
- **Access and cost:** Model license, inference hardware and optional cloud costs separate\.
- **License:** Apache License 2\.0
- **Suggested model effort:** Start with keyword/phrase search then benchmark embedding quality on actual queries\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Local models and inference
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/huggingface/sentence-transformers>)

### [SGLang](<https://github.com/sgl-project/sglang>)

**What it is:** repo · both · Optimized serving runtime for model APIs and batching with configurable cache/parallelism, useful only at measured inference scale\.

- **Setup:** Python or compatible container, model checkpoint and GPU/backend\-specific settings; test local endpoint\.
- **Access and cost:** Free code; cloud inference or managed endpoints billed separately\.
- **License:** Apache\-2\.0\.
- **Suggested model effort:** High
- **Limits / check first:** Serving throughput claims vary by model, GPU and concurrency; small local users may not need infrastructure\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/sgl-project/sglang>) · [Source 2](<https://github.com/sgl-project/sglang/blob/HEAD/README.md>) · [Source 3](<https://github.com/sgl-project/sglang/blob/HEAD/LICENSE>) · [Source 4](<https://huggingface.co/docs/transformers/en/community_integrations/sglang>) · [Source 5](<https://huggingface.co/docs/inference-endpoints/engines/sglang>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://huggingface.co/docs/transformers/en/community_integrations/sglang>)

### [SillyTavern](<https://github.com/sillytavern/sillytavern>)

**What it is:** repo · unknown · Build rich character\-chat and interactive fiction setups\.

- **Setup:** Install frontend and connect a supported local or remote endpoint\.
- **Access and cost:** Public repository; check model licenses, hosting/hardware and optional provider fees before use\.
- **License:** AGPL\-3\.0
- **Suggested model effort:** High
- **Limits / check first:** README and unarchived public repository verified; no installation or independent runtime benchmark\. Community discussion is discovery evidence, not a product\-quality endorsement\.
- **Tags:** community\-discovery, reddit, public repository
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/sillytavern/sillytavern>) · [Source 2](<https://github.com/SillyTavern/SillyTavern>) · [Source 3](<https://github.com/SillyTavern/SillyTavern/blob/release/README.md>) · [Source 4](<https://github.com/SillyTavern/SillyTavern/blob/release/LICENSE>) · [Source 5](<https://www.reddit.com/r/LocalLLaMA/comments/1x80ci1>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://www.reddit.com/r/LocalLLaMA/comments/1x80ci1>)

### [TabbyAPI](<https://github.com/theroyallab/tabbyapi>)

**What it is:** repo · local · Serve ExLlama models over a compatible HTTP API\.

- **Setup:** Install supported environment and select compatible quantization\.
- **Access and cost:** Public repository; check model licenses, hosting/hardware and optional provider fees before use\.
- **License:** AGPL\-3\.0
- **Suggested model effort:** High
- **Limits / check first:** README and unarchived public repository verified; no installation or independent runtime benchmark\. Community discussion is discovery evidence, not a product\-quality endorsement\.
- **Tags:** community\-discovery, reddit, public repository
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/theroyallab/tabbyapi>) · [Source 2](<https://github.com/theroyallab/tabbyAPI>) · [Source 3](<https://github.com/theroyallab/tabbyAPI/blob/main/README.md>) · [Source 4](<https://github.com/theroyallab/tabbyAPI/blob/main/LICENSE>) · [Source 5](<https://www.reddit.com/r/LocalLLaMA/comments/1x0ye23>)

**Documented capabilities (missing = unknown):**

- Browser-based: **yes** · README documents built\-in browser chat client\. (2026-12-30) · [Evidence 1](<https://github.com/theroyallab/tabbyAPI/blob/main/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://www.reddit.com/r/LocalLLaMA/comments/1x0ye23>)

### [Text Generation WebUI](<https://github.com/oobabooga/textgen>)

**What it is:** repo · local · Explore local model inference using several compatible loaders\.

- **Setup:** Use documented installer and supported loaders/weights\.
- **Access and cost:** Public repository; check model licenses, hosting/hardware and optional provider fees before use\.
- **License:** AGPL\-3\.0
- **Suggested model effort:** High
- **Limits / check first:** README and unarchived public repository verified; no installation or independent runtime benchmark\. Community discussion is discovery evidence, not a product\-quality endorsement\.
- **Tags:** community\-discovery, reddit, public repository
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/oobabooga/textgen>) · [Source 2](<https://github.com/oobabooga/textgen/blob/main/README.md>) · [Source 3](<https://github.com/oobabooga/textgen/blob/main/LICENSE>) · [Source 4](<https://www.reddit.com/r/LocalLLaMA/comments/1x0ye23>)

**Documented capabilities (missing = unknown):**

- Offline use: **yes** · README explicitly states offline private mode\. (2026-12-30) · [Evidence 1](<https://github.com/oobabooga/textgen/blob/main/README.md>)
- Mac compatibility: **yes** · README lists portable macOS builds\. (2026-12-30) · [Evidence 1](<https://github.com/oobabooga/textgen/blob/main/README.md>)
- Browser-based: **yes** · README documents browser Web UI\. (2026-12-30) · [Evidence 1](<https://github.com/oobabooga/textgen/blob/main/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://www.reddit.com/r/LocalLLaMA/comments/1x0ye23>)

### [Tokenizers](<https://github.com/huggingface/tokenizers>)

**What it is:** repo · local · Fast text tokenization and custom vocabulary training for language datasets or model integration\.

- **Setup:** Rust/Python/Node package with model tokenizer files; compare token counts against actual runtime\.
- **Access and cost:** Free library; local computation\.
- **License:** Apache\-2\.0\.
- **Suggested model effort:** Medium
- **Limits / check first:** Tokenizer choice differs by model, language and special tokens; counts don't directly predict agent bill\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/huggingface/tokenizers>) · [Source 2](<https://github.com/huggingface/tokenizers/blob/HEAD/README.md>) · [Source 3](<https://github.com/huggingface/tokenizers/blob/HEAD/LICENSE>) · [Source 4](<https://huggingface.co/docs/tokenizers/index>)

### [torchao](<https://github.com/pytorch/ao>)

**What it is:** repo · local · PyTorch\-native model quantization and optimization recipes for compression/accelerated execution on supported devices\.

- **Setup:** Install matching PyTorch/torchao versions; calibrate or select appropriate mode; compare target backend\.
- **Access and cost:** Free code; compute and weights separate\.
- **License:** BSD\-3\-Clause repository license \(check individual contributions/deps\)\.
- **Suggested model effort:** High
- **Limits / check first:** Hardware\-dependent performance and numerical changes; not universal GPU acceleration\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/pytorch/ao>) · [Source 2](<https://github.com/pytorch/ao/blob/HEAD/README.md>) · [Source 3](<https://github.com/pytorch/ao/blob/HEAD/LICENSE>) · [Source 4](<https://huggingface.co/docs/transformers/quantization/torchao>) · [Source 5](<https://huggingface.co/blog/diffusers-quantization>)

### [Transformers](<https://github.com/huggingface/transformers>)

**What it is:** repo · local · Model loading/inference/training components for text, vision and other modalities\.

- **Setup:** Install Python library plus required backend and compatible model assets\.
- **Access and cost:** Model assets may have their own restrictions; hardware/host costs separate\.
- **License:** Apache License 2\.0
- **Suggested model effort:** Use task\-specific model, not an expensive coding model, for repeat inference\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Local models and inference
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/huggingface/transformers>)

### [Transformers\.js](<https://github.com/huggingface/transformers.js>)

**What it is:** repo · local · Browser or Node inference for text/vision/audio tasks, e\.g\. local game classification, embedding and captions without a backend\.

- **Setup:** JavaScript npm package; supported ONNX models, WASM CPU or compatible WebGPU; load/cache locally\.
- **Access and cost:** Free code, on\-device inference; optional model download and device compute\.
- **License:** Apache\-2\.0; model\-specific licensing\.
- **Suggested model effort:** High
- **Limits / check first:** Browser model/operator support and memory vary; check actual WebGPU/WASM fallback and quantized accuracy\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/huggingface/transformers.js>) · [Source 2](<https://github.com/huggingface/transformers.js/blob/HEAD/README.md>) · [Source 3](<https://github.com/huggingface/transformers.js/blob/HEAD/LICENSE>) · [Source 4](<https://huggingface.co/blog/ml-web-games>) · [Source 5](<https://huggingface.co/blog/transformersjs-v4>) · [Source 6](<https://huggingface.co/docs/transformers.js/index>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · Apache\-licensed on\-device runtime; model terms remain separate\. (2026-12-30) · [Evidence 1](<https://github.com/huggingface/transformers.js/blob/HEAD/README.md>)
- Offline use: **yes** · v4 official article documents offline operation after initial runtime/model cache; cache must remain available\. (2026-12-30) · [Evidence 1](<https://github.com/huggingface/transformers.js/blob/HEAD/README.md>) · [Evidence 2](<https://huggingface.co/blog/transformersjs-v4>)
- Browser-based: **yes** · In\-browser inference via WASM/WebGPU\. (2026-12-30) · [Evidence 1](<https://github.com/huggingface/transformers.js/blob/HEAD/README.md>)

### [TRL](<https://github.com/huggingface/trl>)

**What it is:** repo · local · Post\-training workflows including supervised fine\-tuning and preference or reward\-based optimization for a focused model\.

- **Setup:** Python package, compatible model/data and training setup; use documented algorithm and bounded eval\.
- **Access and cost:** Free library; model, dataset, GPU and optional API costs\.
- **License:** Apache\-2\.0\.
- **Suggested model effort:** High
- **Limits / check first:** Reward hacking and data leakage can distort apparent improvements; measure held\-out behavior\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/huggingface/trl>) · [Source 2](<https://github.com/huggingface/trl/blob/HEAD/README.md>) · [Source 3](<https://github.com/huggingface/trl/blob/HEAD/LICENSE>) · [Source 4](<https://huggingface.co/blog/unsloth-trl>) · [Source 5](<https://huggingface.co/docs/trl/index>)

### [Unsloth](<https://github.com/unslothai/unsloth>)

**What it is:** repo · both · Optimized fine\-tuning helpers for supported language and other models to experiment with bounded adapter training\.

- **Setup:** Install supported GPU/Python stack or run configured HF Job; choose compatible model/data and verify training\.
- **Access and cost:** Free source; paid product tiers or cloud GPU Jobs may cost, temporary promotions not assumed ongoing\.
- **License:** Apache\-2\.0 core; AGPL\-3\.0 Desktop and Studio UI, as separately stated by repository; model licenses separate\.
- **Suggested model effort:** High
- **Limits / check first:** Claimed speedups are hardware/model specific; evaluate quality/VRAM locally before switching pipelines\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/unslothai/unsloth>) · [Source 2](<https://github.com/unslothai/unsloth/blob/HEAD/README.md>) · [Source 3](<https://github.com/unslothai/unsloth/blob/HEAD/LICENSE>) · [Source 4](<https://huggingface.co/blog/unsloth-trl>) · [Source 5](<https://huggingface.co/blog/unsloth-jobs>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · Apache core and AGPL UI support local models; hardware and weights separate\. (2026-12-30) · [Evidence 1](<https://github.com/unslothai/unsloth/blob/HEAD/README.md>)
- Mac compatibility: **yes** · Desktop macOS build and Mac installation documented; accelerating training on a specific Mac must be checked separately\. (2026-12-30) · [Evidence 1](<https://github.com/unslothai/unsloth/blob/HEAD/README.md>)
- Codex workflow: **yes** · Official README explicitly supports Codex and documents unsloth start codex\. (2026-12-30) · [Evidence 1](<https://github.com/unslothai/unsloth/blob/HEAD/README.md>)

### [vLLM](<https://github.com/vllm-project/vllm>)

**What it is:** repo · both · High\-throughput language\-model serving for batched and concurrent requests\.

- **Setup:** Use official installation/container instructions for target accelerator\.
- **Access and cost:** GPU compute and model\-weight rights separate\.
- **License:** Apache License 2\.0
- **Suggested model effort:** Only when measured concurrency or throughput requires serving infrastructure\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Local models and inference
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/vllm-project/vllm>)

### [WebLLM](<https://github.com/mlc-ai/web-llm>)

**What it is:** repo · local · WebGPU\-accelerated browser LLM runtime for local interactive chat/dialogue experiments and privacy\-preserving pages\.

- **Setup:** Install npm library, supported compiled MLC weights and WebGPU browser; use worker to keep UI responsive\.
- **Access and cost:** Free library/local inference; weights must be downloaded and licensed separately\.
- **License:** Apache\-2\.0\.
- **Suggested model effort:** High
- **Limits / check first:** No server doesn't mean all files work offline by default; cache and test devices, memory and model support\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/mlc-ai/web-llm>) · [Source 2](<https://github.com/mlc-ai/web-llm/blob/HEAD/README.md>) · [Source 3](<https://github.com/mlc-ai/web-llm/blob/HEAD/LICENSE>) · [Source 4](<https://huggingface.co/blog/llama32>) · [Source 5](<https://huggingface.co/mlc-ai/Qwen3-8B-q4f16_1-MLC>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · Apache\-licensed on\-device runtime; models individually licensed\. (2026-12-30) · [Evidence 1](<https://github.com/mlc-ai/web-llm/blob/HEAD/README.md>)
- Browser-based: **yes** · WebGPU inference runs in\-browser, no server needed\. (2026-12-30) · [Evidence 1](<https://github.com/mlc-ai/web-llm/blob/HEAD/README.md>)

## Audio, speech &amp; sound

### [Audacity](<https://github.com/audacity/audacity>)

**What it is:** repo · local · Waveform editing, cleanup, fades, EQ and audio mastering of voice and sound effect tracks\.

- **Setup:** Install official desktop build; optional VST plugin support\.
- **Access and cost:** Free local; optional separate cloud services\.
- **License:** GPL\-3\.0 overall; individual files/dependencies vary\.
- **Suggested model effort:** Low
- **Limits / check first:** Noise reduction and gain can distort voice; test decoded export and levels\. Review narration, effects and ambience quality before export\.
- **Tags:** general, Audio editing, Audio and speech
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/audacity/audacity>) · [Source 2](<https://github.com/audacity/audacity/blob/HEAD/README.md>) · [Source 3](<https://github.com/audacity/audacity/blob/HEAD/LICENSE.txt>) · [Source 4](<https://www.audacityteam.org>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · Developer explicitly describes free/open source desktop software\. (2026-12-30) · [Evidence 1](<https://www.audacityteam.org>)
- Mac compatibility: **yes** · macOS listed among supported operating systems\. (2026-12-30) · [Evidence 1](<https://www.audacityteam.org>)

### [Audacity MCP](<https://github.com/tachyonshuggy/audacity-mcp>)

**What it is:** repo · local · Expose Audacity cleanup, fades, labels, import/export and macros to MCP clients\.

- **Setup:** Enable Audacity mod\-script\-pipe and configure server per README\.
- **Access and cost:** Free local code under MIT; dependencies and assets may carry separate terms\.
- **License:** MIT
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** Local process access; use a duplicate of audio; verify version compatibility\. Last repository push 2026\-05\-05\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/tachyonshuggy/audacity-mcp>) · [Source 2](<https://forum.audacityteam.org/t/audacity-mcp-control-audacity-with-natural-language-w-claude/152456>)

**Documented capabilities (missing = unknown):**

- Offline use: **unknown** · Local Audacity pipe; agent model may need network\. (2026-12-30) · [Evidence 1](<https://github.com/tachyonshuggy/audacity-mcp>) · [Evidence 2](<https://forum.audacityteam.org/t/audacity-mcp-control-audacity-with-natural-language-w-claude/152456>)
- Mac compatibility: **yes** · Maintainer explicitly documents macOS as supported\. (2026-12-30) · [Evidence 1](<https://github.com/tachyonshuggy/audacity-mcp>) · [Evidence 2](<https://forum.audacityteam.org/t/audacity-mcp-control-audacity-with-natural-language-w-claude/152456>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://forum.audacityteam.org/t/audacity-mcp-control-audacity-with-natural-language-w-claude/152456>)

### [AudioCraft](<https://github.com/facebookresearch/audiocraft>)

**What it is:** repo · unknown · Research code for original nonmusical effects, ambient audio and music model experiments\.

- **Setup:** Python/PyTorch and compatible downloaded checkpoints\.
- **Access and cost:** Free code/models for permitted noncommercial use; GPU compute\.
- **License:** MIT code; weights CC\-BY\-NC\-4\.0\.
- **Suggested model effort:** High
- **Limits / check first:** Not for reproducing protected music; model weights are not automatically commercially licensed\.
- **Tags:** general, Audio generation research
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/facebookresearch/audiocraft>) · [Source 2](<https://github.com/facebookresearch/audiocraft/blob/HEAD/README.md>) · [Source 3](<https://github.com/facebookresearch/audiocraft/blob/HEAD/LICENSE>) · [Source 4](<https://github.com/facebookresearch/audiocraft/blob/HEAD/LICENSE_weights>)

### [CosyVoice](<https://github.com/qwenaudio/cosyvoice>)

**What it is:** repo · local · Multilingual zero\-shot/speaker\-conditioned speech synthesis and voice deployment research\.

- **Setup:** Python/project environment and compatible model weights; GPU practical\.
- **Access and cost:** Free local code; download models and supply compute\.
- **License:** Apache\-2\.0 repository; weights and voices check their model cards\.
- **Suggested model effort:** High
- **Limits / check first:** Language coverage and consent for reference voices must be checked; no claim of Nepali support\.
- **Tags:** general, Voice generation
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/QwenAudio/CosyVoice>) · [Source 2](<https://github.com/QwenAudio/CosyVoice/blob/HEAD/README.md>) · [Source 3](<https://github.com/QwenAudio/CosyVoice/blob/HEAD/LICENSE>)

### [De\-Breather for Audacity](<https://github.com/meantemperature/debreather-for-audacity>)

**What it is:** repo · local · Mark and reduce breaths in voiceover to preserve natural narration\.

- **Setup:** Install Nyquist detect/reduce plug\-ins inside Audacity\.
- **Access and cost:** Public code visible; commercial rights/cost not verified\.
- **License:** License not identified by primary repository metadata; verify explicit terms before reuse\.
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** Tuning required for different voices; confirm labels before reduction\. Last repository push 2026\-04\-28\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/MeanTemperature/DeBreather-for-Audacity>) · [Source 2](<https://forum.audacityteam.org/t/de-breather-spectral-breath-detection-and-reduction-for-spoken-word-recordings/152304>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://forum.audacityteam.org/t/de-breather-spectral-breath-detection-and-reduction-for-spoken-word-recordings/152304>)

### [F5\-TTS](<https://github.com/swivid/f5-tts>)

**What it is:** repo · unknown · Reference\-conditioned speech generation for experimentation with consented voices\.

- **Setup:** Python/PyTorch, supported checkpoint, optional Apple Silicon path\.
- **Access and cost:** Free for permitted noncommercial model use; commercial rights not automatic\.
- **License:** MIT code; pretrained model weights CC\-BY\-NC due training data\.
- **Suggested model effort:** High
- **Limits / check first:** Do not assume monetized narration permitted on pretrained model; use only authorized reference voices\.
- **Tags:** general, Voice generation
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/SWivid/F5-TTS>) · [Source 2](<https://github.com/SWivid/F5-TTS/blob/HEAD/README.md>) · [Source 3](<https://github.com/SWivid/F5-TTS/blob/HEAD/LICENSE>) · [Source 4](<https://github.com/SWivid/F5-TTS#license>)

### [How to make your 3D worlds sound better](<https://developers.openai.com/blog/how-to-make-your-3d-worlds-sound-better>)

**What it is:** docs · unknown · Examples of spatial audio, movement\-driven layering and sound\-review workflows\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Official OpenAI article loaded
- **License:** Not an open\-source repository; see linked creator/product terms
- **Suggested model effort:** Medium \(suggested reasoning effort; not benchmarked\)
- **Limits / check first:** Case study, not a universal audio preset; use original or authorized recordings\. Original ambience and specific sound\-cue iteration\.
- **Tags:** general, Audio production, Creative engineering guides, Coding agents &amp; skills
- **Primary-source evidence (2026-12-30):** [Source 1](<https://developers.openai.com/blog/how-to-make-your-3d-worlds-sound-better>)

### [Kokoro](<https://github.com/hexgrad/kokoro>)

**What it is:** repo · local · Compact 82M local TTS for supported\-language short narration and rapid drafts\.

- **Setup:** Python, model/voice files, platform phonemizer; Apple Silicon instructions\.
- **Access and cost:** Free local\.
- **License:** Apache\-2\.0 code/weights per README\.
- **Suggested model effort:** Medium \(suggested reasoning effort; not benchmarked\)
- **Limits / check first:** Nepali support not verified and not assumed; check official language list; don't impersonate voices\. Original narration; verify language coverage and voice rights\.
- **Tags:** general, Voice generation, Audio and speech
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/hexgrad/kokoro>) · [Source 2](<https://github.com/hexgrad/kokoro/blob/HEAD/README.md>) · [Source 3](<https://github.com/hexgrad/kokoro/blob/HEAD/LICENSE>) · [Source 4](<https://x.com/everyonebpup/status/2137120456121409974>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · README documents Apple silicon inference acceleration\. (2026-12-30) · [Evidence 1](<https://github.com/hexgrad/kokoro/blob/HEAD/README.md>)

### [MLX Audio](<https://github.com/blaizzy/mlx-audio>)

**What it is:** repo · local · Local speech/audio model inference on Apple Silicon; useful for captioning, original narration experiments and audio pipelines\.

- **Setup:** Python/MLX package, compatible converted checkpoint; documented CLI/API or Swift\-specific integration\.
- **Access and cost:** Free source local runtime; model access, file sizes and model license vary\.
- **License:** MIT code; each model separately licensed\.
- **Suggested model effort:** High
- **Limits / check first:** Nepali not guaranteed by toolkit; verify speaker consent, language, memory and actual audio quality\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/blaizzy/mlx-audio>) · [Source 2](<https://github.com/blaizzy/mlx-audio/blob/HEAD/README.md>) · [Source 3](<https://github.com/blaizzy/mlx-audio/blob/HEAD/LICENSE>) · [Source 4](<https://huggingface.co/mlx-community/fish-audio-drama-3-4bit>) · [Source 5](<https://huggingface.co/aruntemme/maya2-native-mlx-bf16>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · MIT code runs locally; compatible checkpoints separately licensed\. (2026-12-30) · [Evidence 1](<https://github.com/blaizzy/mlx-audio/blob/HEAD/README.md>)
- Mac compatibility: **yes** · Apple Silicon M1–M4 support and macOS installation documented\. (2026-12-30) · [Evidence 1](<https://github.com/blaizzy/mlx-audio/blob/HEAD/README.md>)

### [NeuTTS Mini 1](<https://github.com/neuphonic/neutts>)

**What it is:** repo · local · On\-device TTS with streaming word timings for narration/caption synchronization on CPUs and Apple devices\.

- **Setup:** Python package or documented Swift/C runtime; request access to Mini 1 weights; use permitted speaker references\.
- **Access and cost:** No hosted API required after authorized download; research and limited commercial usage subject to license\.
- **License:** NeuTTS Open License 1\.1 for Mini 1; encoder Apache\-2\.0, Japanese dictionary BSD\-3\-Clause; other variants differ\.
- **Suggested model effort:** Medium
- **Limits / check first:** Nine supported languages exclude Nepali; gated checkpoint needs consent/account; never clone a voice without permission; no measured audio quality here\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/neuphonic/neutts>) · [Source 2](<https://github.com/neuphonic/neutts/blob/HEAD/README.md>) · [Source 3](<https://github.com/neuphonic/neutts/blob/HEAD/LICENSE>) · [Source 4](<https://huggingface.co/neuphonic/neutts-mini-1>) · [Source 5](<https://huggingface.co/spaces/neuphonic/neutts-mini-1>)

**Documented capabilities (missing = unknown):**

- Offline use: **yes** · Offline after authorized model download; text and audio stay on device\. (2026-12-30) · [Evidence 1](<https://github.com/neuphonic/neutts/blob/HEAD/README.md>)
- Mac compatibility: **yes** · Apple Silicon macOS 13\+ explicitly documented\. (2026-12-30) · [Evidence 1](<https://github.com/neuphonic/neutts/blob/HEAD/README.md>)

### [Pedalboard](<https://github.com/spotify/pedalboard>)

**What it is:** repo · local · Python batch processing of voice and sound effect tracks with compressors, EQ, filters and plugin automation\.

- **Setup:** Python package and compatible audio plugins if needed\.
- **Access and cost:** Free local; optional commercial VST/AU plugins\.
- **License:** GPL\-3\.0; user\-installed plugins have separate terms\.
- **Suggested model effort:** Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\.
- **Limits / check first:** Measure loudness and clipping, review voice intelligibility; plugin licensing/build compatibility\. README and repository identity checked; no installation, technical benchmark, or pricing verification performed\.
- **Tags:** general, Audio effects &amp; post\-production, audio &amp; speech, Audio &amp; speech
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/spotify/pedalboard>) · [Source 2](<https://github.com/spotify/pedalboard/blob/HEAD/README.md>) · [Source 3](<https://github.com/spotify/pedalboard/blob/HEAD/LICENSE>) · [Source 4](<https://github.com/spotify/pedalboard/blob/master/README.md>) · [Source 5](<https://github.com/spotify/pedalboard/blob/master/LICENSE>)

### [Piper](<https://github.com/ohf-voice/piper1-gpl>)

**What it is:** repo · local · Offline TTS engine with lightweight voice models for narration and accessibility\.

- **Setup:** Python package plus supported ONNX voice and config; native app community options\.
- **Access and cost:** Free local; voice files from upstream catalog\.
- **License:** GPL\-3\.0 engine; each voice checkpoint separately licensed\.
- **Suggested model effort:** Medium
- **Limits / check first:** Check language and individual voice rights; local CPU quality varies\.
- **Tags:** general, Voice generation
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/OHF-Voice/piper1-gpl>) · [Source 2](<https://github.com/OHF-Voice/piper1-gpl/blob/HEAD/README.md>) · [Source 3](<https://github.com/OHF-Voice/piper1-gpl/blob/HEAD/COPYING>) · [Source 4](<https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/COMMERCIAL_USE.md>)

### [Qwen3\-TTS](<https://github.com/qwenlm/qwen3-tts>)

**What it is:** repo · local · Multilingual text\-to\-speech family with voice design, streaming and supported speaker\-reference modes for original narration\.

- **Setup:** Python package and suitable official checkpoint, compatible PyTorch hardware; use consented voices\.
- **Access and cost:** Free code and selected Apache\-licensed official weights; optional hosted inference/compute may cost\.
- **License:** Apache\-2\.0 code and referenced 0\.6B Base/1\.7B VoiceDesign checkpoint cards\.
- **Suggested model effort:** High
- **Limits / check first:** Ten documented major languages do not include Nepali; validate actual narration and rights to speaker identity\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/qwenlm/qwen3-tts>) · [Source 2](<https://github.com/QwenLM/Qwen3-TTS>) · [Source 3](<https://github.com/QwenLM/Qwen3-TTS/blob/HEAD/README.md>) · [Source 4](<https://github.com/QwenLM/Qwen3-TTS/blob/HEAD/LICENSE>) · [Source 5](<https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base>) · [Source 6](<https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · Repository and referenced official checkpoint cards use Apache\-2\.0; compatible device required\. (2026-12-30) · [Evidence 1](<https://github.com/QwenLM/Qwen3-TTS/blob/HEAD/README.md>) · [Evidence 2](<https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base>)

### [SAM Audio](<https://github.com/facebookresearch/sam-audio>)

**What it is:** repo · unknown · Prompt\-guided sound separation from a user\-provided audio mixture for editing and cleanup\.

- **Setup:** Python, model checkpoint approval and compatible GPU\.
- **Access and cost:** Checkpoint access request/authentication required; CUDA recommended\.
- **License:** Custom SAM License, not OSI open\-source\.
- **Suggested model effort:** High
- **Limits / check first:** Output may contain artifacts; rights to original recording and license terms still apply\.
- **Tags:** general, Audio separation
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/facebookresearch/sam-audio>) · [Source 2](<https://github.com/facebookresearch/sam-audio/blob/HEAD/README.md>) · [Source 3](<https://github.com/facebookresearch/sam-audio/blob/HEAD/LICENSE>)

### [SFX Kit](<https://github.com/wyzowl/sfx-kit>)

**What it is:** repo · unknown · 320 sound effects with structured timing and level data useful for automated audiovisual editing\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Public asset collection
- **License:** CC0\-1\.0
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Audition individual effects, align sync points to action, and check mix/headroom rather than stacking all layers\.
- **Tags:** general, Audio assets and sound effects
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/wyzowl/sfx-kit>)

### [sherpa\-onnx](<https://github.com/k2-fsa/sherpa-onnx>)

**What it is:** repo · local · Portable local speech recognition, TTS, speaker and wake\-word functions using compatible ONNX models\.

- **Setup:** Use platform packages/API or CLI and supported pretrained model; documented mobile/Mac/native/WASM paths\.
- **Access and cost:** Free code/local runtime; weights have individual licenses and hardware needs\.
- **License:** Apache\-2\.0\.
- **Suggested model effort:** Medium
- **Limits / check first:** Model quality, language support and platform coverage vary; confirm chosen checkpoints and voice permissions\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/k2-fsa/sherpa-onnx>) · [Source 2](<https://github.com/k2-fsa/sherpa-onnx/blob/HEAD/README.md>) · [Source 3](<https://github.com/k2-fsa/sherpa-onnx/blob/HEAD/LICENSE>) · [Source 4](<https://huggingface.co/spaces/k2-fsa/text-to-speech/blob/main/model.py>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · Apache code; model terms separate\. (2026-12-30) · [Evidence 1](<https://github.com/k2-fsa/sherpa-onnx/blob/HEAD/README.md>)
- Offline use: **yes** · Offline ASR and TTS available with appropriate local models; streaming APIs differ\. (2026-12-30) · [Evidence 1](<https://github.com/k2-fsa/sherpa-onnx/blob/HEAD/README.md>)
- Mac compatibility: **yes** · Platform table explicitly includes macOS arm64 and x64\. (2026-12-30) · [Evidence 1](<https://github.com/k2-fsa/sherpa-onnx/blob/HEAD/README.md>)
- Browser-based: **yes** · WASM browser inference versions and examples documented\. (2026-12-30) · [Evidence 1](<https://github.com/k2-fsa/sherpa-onnx/blob/HEAD/README.md>)

### [Soundstage Cues](<https://github.com/itsdways/soundstage-cues>)

**What it is:** repo · local · Author repeatable spatial ambience and non\-musical interaction effects using editable cues and WAV exports\.

- **Setup:** Node/Python local static server; no npm dependency for basic usage\.
- **Access and cost:** Free local MIT source\.
- **License:** MIT
- **Suggested model effort:** Suggested: Medium for cue editing; High for engine integration and listening review\.
- **Limits / check first:** Procedural effects, not verified field recordings or binaural acoustics\.
- **Tags:** community, local, verified source, Audio &amp; speech
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/itsdways/soundstage-cues>)

### [Speakrail](<https://github.com/speakrail/speakrail>)

**What it is:** repo · local · Experiment with a local full\-duplex speech agent\.

- **Setup:** Follow supported GPU/model setup; benchmark on actual hardware\.
- **Access and cost:** Public repository; check model licenses, hosting/hardware and optional provider fees before use\.
- **License:** Apache\-2\.0
- **Suggested model effort:** Medium
- **Limits / check first:** NVIDIA 12GB\+ GPU documented; author\-reported latency not independently benchmarked\. Community discussion is discovery evidence, not a product\-quality endorsement\.
- **Tags:** community\-discovery, reddit, public repository
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/speakrail/speakrail>) · [Source 2](<https://github.com/speakrail/speakrail/blob/main/README.md>) · [Source 3](<https://github.com/speakrail/speakrail/blob/main/LICENSE>) · [Source 4](<https://www.reddit.com/r/LocalLLM/comments/1wz22gp/speakrail_a_local_voice_agent_that_rivals_gptlive>)

**Documented capabilities (missing = unknown):**

- Browser-based: **yes** · README documents browser microphone frontend\. (2026-12-30) · [Evidence 1](<https://github.com/speakrail/speakrail/blob/main/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://www.reddit.com/r/LocalLLM/comments/1wz22gp/speakrail_a_local_voice_agent_that_rivals_gptlive>)

### [Stem Fission](<https://github.com/facebookresearch/stem-fission>)

**What it is:** repo · local · Separate stems of your own or authorized audio using a research model\.

- **Setup:** Python3\.11\+; documented uv install; Large model requires several GB of model weights and GPU memory\.
- **Access and cost:** MIT code/weights as documented; check dependency encoder licenses and compute costs\.
- **License:** MIT
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** GPU strongly recommended; quality varies by source recording\. Do not extract externally protected music\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, hacker\-news
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/facebookresearch/stem-fission>) · [Source 2](<https://github.com/facebookresearch/stem-fission/blob/HEAD/README.md>) · [Source 3](<https://github.com/facebookresearch/stem-fission/blob/HEAD/LICENSE>) · [Source 4](<https://news.ycombinator.com/item?id=51094636>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://news.ycombinator.com/item?id=51094636>)

### [Web Audio Three\.js Starter](<https://github.com/7g3n/web-audio-threejs-starter>)

**What it is:** repo · local · Prototype local audio\-driven effects with React Three Fiber\.

- **Setup:** Follow npm setup and use browser Web Audio controls\.
- **Access and cost:** Free local code under MIT; dependencies and assets may carry separate terms\.
- **License:** MIT
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** Starter not full editing/export suite; browser autoplay constraints\. Last repository push 2026\-08\-01\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/7g3n/web-audio-threejs-starter>) · [Source 2](<https://discourse.threejs.org/t/audio-reactive-3d-visualizer-three-js-web-audio-api-with-in-browser-mp4-export/92234>)

**Documented capabilities (missing = unknown):**

- Browser-based: **yes** · Browser runtime or web interface described by maintainers\. (2026-12-30) · [Evidence 1](<https://github.com/7g3n/web-audio-threejs-starter>) · [Evidence 2](<https://discourse.threejs.org/t/audio-reactive-3d-visualizer-three-js-web-audio-api-with-in-browser-mp4-export/92234>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://discourse.threejs.org/t/audio-reactive-3d-visualizer-three-js-web-audio-api-with-in-browser-mp4-export/92234>)

## Automation &amp; productivity

### [Agent HUD Open](<https://github.com/jazzenchen/agent-hud-open>)

**What it is:** repo · local · View coding session activity, usage indicators and pending attention from one desktop HUD\.

- **Setup:** Native desktop installer/CLI per upstream docs; review supported client fields\.
- **Access and cost:** Source available to browse under Apache 2\.0; model calls and platform integration separate\.
- **License:** Apache\-2\.0
- **Suggested model effort:** Medium
- **Limits / check first:** Usage labels may be provider estimates; check official quotas before planning\. Session telemetry can contain private data\. Default\-branch commit dated 2026\-12\-30\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/jazzenchen/agent-hud-open>) · [Source 2](<https://github.com/jazzenchen/agent-hud-open/blob/HEAD/README.md>) · [Source 3](<https://github.com/jazzenchen/agent-hud-open/commit/3b1f608357f6d0045dea1e2c75d0e4e01698ad23>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · README documents Mac Homebrew and Codex support\. (2026-12-30) · [Evidence 1](<https://github.com/jazzenchen/agent-hud-open/blob/HEAD/README.md>)
- Codex workflow: **yes** · README documents Mac Homebrew and Codex support\. (2026-12-30) · [Evidence 1](<https://github.com/jazzenchen/agent-hud-open/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/jastfan/github-trending/blob/main/archives/2026-12/2026-12-26.md>)

### [Agent Standup](<https://github.com/atoll92/agent-standup>)

**What it is:** repo · local · Observe existing coding\-agent sessions via visual replay and activity status instead of stopping runs for updates\.

- **Setup:** VS Code extension, terminal command or macOS desktop app reads local rollout records\.
- **Access and cost:** Free local viewer; optional reviewing agents may incur model usage\.
- **License:** MIT
- **Suggested model effort:** Medium
- **Limits / check first:** Unofficial; session formats change; read\-only playback differs from optional reviewer and messaging modes that can transmit source data\. Default\-branch commit dated 2026\-12\-28\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/atoll92/agent-standup>) · [Source 2](<https://github.com/Atoll92/agent-standup>) · [Source 3](<https://github.com/Atoll92/agent-standup/blob/HEAD/README.md>) · [Source 4](<https://github.com/Atoll92/agent-standup/commit/9403fa7439b207a6ddadc23630db6c48903d2cac>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · README offers free Mac download and documents Codex local rollouts\. (2026-12-30) · [Evidence 1](<https://github.com/Atoll92/agent-standup/blob/HEAD/README.md>)
- Mac compatibility: **yes** · README offers free Mac download and documents Codex local rollouts\. (2026-12-30) · [Evidence 1](<https://github.com/Atoll92/agent-standup/blob/HEAD/README.md>)
- Codex workflow: **yes** · README offers free Mac download and documents Codex local rollouts\. (2026-12-30) · [Evidence 1](<https://github.com/Atoll92/agent-standup/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/openai/codex/discussions/54333>)

### [AI Memory](<https://github.com/akitaonrails/ai-memory>)

**What it is:** repo · local · Capture selected project context and hand off work between local coding CLI sessions\.

- **Setup:** Local service and optional client hooks; review data storage and synchronization before enabling\.
- **Access and cost:** Free local source; model and embedding configuration may incur optional costs\.
- **License:** MIT
- **Suggested model effort:** High
- **Limits / check first:** Reads and writes session content; review scope, backups, and offline configuration\. Don't enable unsafe modes\. Default\-branch commit dated 2026\-12\-27\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/akitaonrails/ai-memory>) · [Source 2](<https://github.com/akitaonrails/ai-memory/blob/HEAD/README.md>) · [Source 3](<https://github.com/akitaonrails/ai-memory/commit/5d22708a12e72bce1e5a69ca947abc1b20a37ad2>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · README documents supported macOS and Codex, native menu bar and local capture\. (2026-12-30) · [Evidence 1](<https://github.com/akitaonrails/ai-memory/blob/HEAD/README.md>)
- Codex workflow: **yes** · README documents supported macOS and Codex, native menu bar and local capture\. (2026-12-30) · [Evidence 1](<https://github.com/akitaonrails/ai-memory/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/jastfan/github-trending/blob/main/archives/2026-12/2026-12-29.md>)

### [Anarlog](<https://github.com/fastrepl/anarlog>)

**What it is:** repo · local · Keep privately controlled meeting notes and transcription workflow with local storage and bring\-your\-own\-key options\.

- **Setup:** Native desktop app with documented Mac install path; configure permitted microphone and model connections only if wanted\.
- **Access and cost:** Free source; optional provider keys and model usage may cost\.
- **License:** MIT
- **Suggested model effort:** Medium
- **Limits / check first:** Meeting recording requires consent; local storage isn't proof remote inference is disabled\. Never send sensitive content without authorization\. Default\-branch commit dated 2026\-12\-30\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/fastrepl/anarlog>) · [Source 2](<https://github.com/fastrepl/anarlog/blob/HEAD/README.md>) · [Source 3](<https://github.com/fastrepl/anarlog/commit/0f748311e2e3574a172b514b08e2e501be75a41e>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · README documents native macOS app\. (2026-12-30) · [Evidence 1](<https://github.com/fastrepl/anarlog/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/jastfan/github-trending/blob/main/archives/2026-12/2026-12-24.md>)

### [Anthropic Sandbox Runtime](<https://github.com/anthropics/sandbox-runtime>)

**What it is:** repo · local · OS\-backed process sandboxing for agent subprocesses and narrower filesystem/network permissions\.

- **Setup:** Follow official install instructions and configure restrictions; test the boundary with synthetic files\.
- **Access and cost:** No model required by runtime; provider usage and host costs separate\.
- **License:** Apache License 2\.0
- **Suggested model effort:** High for threat model; deterministic sandbox tests thereafter\. Not a complete security proof\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Privacy and productivity
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/anthropics/sandbox-runtime>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>)

### [Beads](<https://github.com/gastownhall/beads>)

**What it is:** repo · local · Track project issues and dependencies across agent sessions using durable structured tasks\.

- **Setup:** Local CLI with Git\-oriented workflows; explicit optional agent integrations alter files and hooks\.
- **Access and cost:** Free local source; model/tool costs separate\.
- **License:** MIT
- **Suggested model effort:** Medium
- **Limits / check first:** Review generated task state and keep hook/config changes scoped; avoid duplicating existing project notes\. Default\-branch commit dated 2026\-12\-29\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/gastownhall/beads>) · [Source 2](<https://github.com/gastownhall/beads/blob/HEAD/README.md>) · [Source 3](<https://github.com/gastownhall/beads/commit/0c7c59330f4d47d492923af2575eee1e7051941f>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · README documents macOS support and a Codex\-aware setup command\. (2026-12-30) · [Evidence 1](<https://github.com/gastownhall/beads/blob/HEAD/README.md>)
- Codex workflow: **yes** · README documents macOS support and a Codex\-aware setup command\. (2026-12-30) · [Evidence 1](<https://github.com/gastownhall/beads/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/jastfan/github-trending/blob/main/archives/2026-12/2026-12-29.md>)

### [Claude Handoff](<https://github.com/neoacar/claude-handoff>)

**What it is:** repo · local · Export and import individual agent sessions when changing computers, with path remapping and redaction\.

- **Setup:** Node CLI; inspect export and dry\-run before importing; actual agent login remains necessary\.
- **Access and cost:** Free local tool; Codex or Claude account still required for resumed inference\.
- **License:** MIT
- **Suggested model effort:** Medium
- **Limits / check first:** Not official sync; README says forks cannot be exported and macOS is not directly tested; encrypted summaries and account\-bound fields may differ\. Default\-branch commit dated 2026\-12\-26\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/neoacar/claude-handoff>) · [Source 2](<https://github.com/NeoAcar/claude-handoff>) · [Source 3](<https://github.com/NeoAcar/claude-handoff/blob/HEAD/README.md>) · [Source 4](<https://github.com/NeoAcar/claude-handoff/commit/387836a660201e1388ecd8f5401c0fb8d0c6aa9c>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · README provides Codex export and resume; local processing without separate service\. (2026-12-30) · [Evidence 1](<https://github.com/NeoAcar/claude-handoff/blob/HEAD/README.md>)
- Codex workflow: **yes** · README provides Codex export and resume; local processing without separate service\. (2026-12-30) · [Evidence 1](<https://github.com/NeoAcar/claude-handoff/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/openai/codex/issues/47087>)

### [Claude\-Mem](<https://github.com/thedotmack/claude-mem>)

**What it is:** repo · local · Persistent context capture for multiple supported coding agents, including Claude Code and Codex\. Only consider if continuity is a demonstrated blocker\.

- **Setup:** Review capture scope, storage, retention, redaction and provider disclosure; do not install on sensitive workspaces without explicit permission\.
- **Access and cost:** Model calls and data storage may cost separately; license restrictions check upstream\.
- **License:** Apache\-2\.0 for open\-source core; review any separate hosted or commercial features\.
- **Suggested model effort:** Do not ingest private sessions or secrets without explicit authorization; deterministic summaries preferred when enough\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Privacy and productivity
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/thedotmack/claude-mem>) · [Source 2](<https://github.com/thedotmack/claude-mem/blob/main/docs/license.md>)

### [CodexBar](<https://github.com/steipete/codexbar>)

**What it is:** repo · local · macOS menu\-bar utility for supported coding\-model usage and account statistics\.

- **Setup:** Install official release; check provider compatibility and privacy before adding accounts\.
- **Access and cost:** Provider subscriptions and usage quotas unchanged; app licensing separate\.
- **License:** MIT License
- **Suggested model effort:** No model effort for quota monitoring; rely on provider dashboard for authoritative billing\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Privacy and productivity
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/steipete/CodexBar>)

### [Dardo](<https://github.com/manurueda/dardo>)

**What it is:** repo · local · Use voice commands to interact with a desktop coding assistant\.

- **Setup:** Review official macOS Apple silicon requirements and permissions; connect a supported signed\-in Claude or Codex CLI\.
- **Access and cost:** MIT source; chosen AI account/API may cost\.
- **License:** MIT
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** Microphone, accessibility and screen access are sensitive; audit and authorize permissions rather than bypass safeguards\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, hacker\-news
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/manurueda/dardo>) · [Source 2](<https://github.com/manurueda/dardo/blob/HEAD/README.md>) · [Source 3](<https://github.com/manurueda/dardo/blob/HEAD/LICENSE>) · [Source 4](<https://news.ycombinator.com/item?id=51011192>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · Apple silicon macOS14\+ (2026-12-30) · [Evidence 1](<https://github.com/manurueda/dardo/blob/HEAD/README.md>)
- Codex workflow: **yes** · Documented Codex CLI backend (2026-12-30) · [Evidence 1](<https://github.com/manurueda/dardo/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://news.ycombinator.com/item?id=51011192>)

### [deja\-vu](<https://github.com/vshulcz/deja-vu>)

**What it is:** repo · local · Search local session histories from several coding agents, returning prior project decisions and working remedies\.

- **Setup:** Standalone Go binary with CLI, TUI and optional MCP; inspect documented per\-client configuration\.
- **Access and cost:** Free local indexing and search; no model calls required for its own search\.
- **License:** MIT
- **Suggested model effort:** Medium
- **Limits / check first:** Indexes private session files; inspect retention and project isolation before enabling optional hooks or cross\-machine sync\. Default\-branch commit dated 2026\-12\-30\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/vshulcz/deja-vu>) · [Source 2](<https://github.com/vshulcz/deja-vu/blob/HEAD/README.md>) · [Source 3](<https://github.com/vshulcz/deja-vu/commit/d82718ae85f2a5d36bef1d08815c0b025fd8419a>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · Local search uses SQLite FTS and no LLM calls; README includes Homebrew and Codex setup\. (2026-12-30) · [Evidence 1](<https://github.com/vshulcz/deja-vu/blob/HEAD/README.md>)
- Offline use: **yes** · Local search uses SQLite FTS and no LLM calls; README includes Homebrew and Codex setup\. (2026-12-30) · [Evidence 1](<https://github.com/vshulcz/deja-vu/blob/HEAD/README.md>)
- Mac compatibility: **yes** · Local search uses SQLite FTS and no LLM calls; README includes Homebrew and Codex setup\. (2026-12-30) · [Evidence 1](<https://github.com/vshulcz/deja-vu/blob/HEAD/README.md>)
- Codex workflow: **yes** · Local search uses SQLite FTS and no LLM calls; README includes Homebrew and Codex setup\. (2026-12-30) · [Evidence 1](<https://github.com/vshulcz/deja-vu/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/openai/codex/discussions/43598>)

### [Dify](<https://github.com/langgenius/dify>)

**What it is:** repo · both · Visual platform for building RAG and AI workflows with managed run logs\.

- **Setup:** Review deployment guide and license; configure model/provider and access control\.
- **Access and cost:** Current public main code is Apache\-2\.0; managed service, compute and models remain separate, and earlier versions may use different license terms\.
- **License:** Apache\-2\.0 for current main branch verified Dec 30, 2026; earlier releases had extra Dify\-specific terms, so check exact release license\.
- **Suggested model effort:** Medium design and measured prototype; do not add server overhead to a private local app without need\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Workflow automation
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/langgenius/dify>) · [Source 2](<https://github.com/langgenius/dify/blob/main/LICENSE>) · [Source 3](<https://x.com/everyonebpup/status/2137120456121409974>)

### [Karakeep](<https://github.com/karakeep-app/karakeep>)

**What it is:** repo · unknown · Organize bookmarks and personal saved links with optional AI\-assisted metadata\.

- **Setup:** Deploy self\-hosted setup; configure optional AI provider\.
- **Access and cost:** Public repository; check model licenses, hosting/hardware and optional provider fees before use\.
- **License:** AGPL\-3\.0
- **Suggested model effort:** Medium
- **Limits / check first:** README and unarchived public repository verified; no installation or independent runtime benchmark\. Community discussion is discovery evidence, not a product\-quality endorsement\.
- **Tags:** community\-discovery, reddit, public repository
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/karakeep-app/karakeep>) · [Source 2](<https://github.com/karakeep-app/karakeep/blob/main/README.md>) · [Source 3](<https://github.com/karakeep-app/karakeep/blob/main/LICENSE>) · [Source 4](<https://www.reddit.com/r/LocalLLaMA/comments/1vb4s1n>)

**Documented capabilities (missing = unknown):**

- Codex workflow: **yes** · README lists official MCP server integration with Codex\. (2026-12-30) · [Evidence 1](<https://github.com/karakeep-app/karakeep/blob/main/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://www.reddit.com/r/LocalLLaMA/comments/1vb4s1n>)

### [Langflow](<https://github.com/langflow-ai/langflow>)

**What it is:** repo · both · Visual builder for model\-backed flows, tool integrations and retrieval prototypes\.

- **Setup:** Install supported package/container; configure only necessary providers\.
- **Access and cost:** Resource, model and optional hosted costs separate\.
- **License:** MIT License
- **Suggested model effort:** Useful for visual flow debugging; use simpler scripts when workflow is small\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Workflow automation
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/langflow-ai/langflow>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>)

### [LangGraph](<https://github.com/langchain-ai/langgraph>)

**What it is:** repo · local · Stateful agent graph with checkpoints and explicit branching for controlled orchestration\.

- **Setup:** Install Python/JS package and provide model/tools appropriate to the application\.
- **Access and cost:** Model calls and optional hosted features cost separately; pricing not verified\.
- **License:** MIT License
- **Suggested model effort:** High for complex graph design; keep ordinary single\-agent workflows simple\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Workflow automation
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/langchain-ai/langgraph>)

### [Mailspring](<https://github.com/foundry376/mailspring>)

**What it is:** repo · local · Manage mail with a desktop client supporting view plugins and optional AI assistance\.

- **Setup:** Use official macOS, Windows or Linux distribution; inspect plugin permissions\.
- **Access and cost:** GPL\-3\.0 source; mail and AI providers have their own accounts and costs\.
- **License:** GPL\-3\.0
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** Mail retrieval needs provider access; plugins can handle sensitive mail, so audit scopes\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, hacker\-news
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/Foundry376/Mailspring>) · [Source 2](<https://github.com/Foundry376/Mailspring/blob/HEAD/README.md>) · [Source 3](<https://github.com/Foundry376/Mailspring/blob/HEAD/LICENSE.md>) · [Source 4](<https://news.ycombinator.com/item?id=50937849>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · Official macOS client (2026-12-30) · [Evidence 1](<https://github.com/Foundry376/Mailspring/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://news.ycombinator.com/item?id=50937849>)

### [n8n](<https://github.com/n8n-io/n8n>)

**What it is:** repo · both · Visual multi\-step workflows for connectors, alerts and scheduled tasks, avoiding bespoke scripts for routine orchestration\.

- **Setup:** Use documented Docker/npm installation or supported hosted service\.
- **Access and cost:** Source\-available Sustainable Use/Enterprise terms; not a conventional permissive OSS license\. Hosted pricing not verified\.
- **License:** Source\-available Sustainable Use License and separate n8n Enterprise License; fair\-code, not conventional permissive OSS\.
- **Suggested model effort:** Medium for workflow design; deterministic schedules thereafter\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Workflow automation
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/n8n-io/n8n>) · [Source 2](<https://github.com/n8n-io/n8n/blob/master/LICENSE.md>) · [Source 3](<https://x.com/everyonebpup/status/2137120456121409974>)

### [n8n Werk](<https://github.com/n8n-io/werk>)

**What it is:** repo · local · Experiment with a desktop agent workspace that can schedule specialized work\.

- **Setup:** Use official research\-preview installer; macOS Apple silicon 12\+, Windows/Linux documented\.
- **Access and cost:** Apache source; backend models and subscriptions may cost\.
- **License:** Apache\-2\.0
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** Research preview; performance or token savings have not been independently verified\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, hacker\-news
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/n8n-io/werk>) · [Source 2](<https://github.com/n8n-io/werk/blob/HEAD/README.md>) · [Source 3](<https://github.com/n8n-io/werk/blob/HEAD/LICENSE>) · [Source 4](<https://news.ycombinator.com/item?id=50992747>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · Apple silicon macOS12\+ (2026-12-30) · [Evidence 1](<https://github.com/n8n-io/werk/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://news.ycombinator.com/item?id=50992747>)

### [OpenAI Symphony](<https://github.com/openai/symphony>)

**What it is:** repo · both · Experimental reference architecture for isolated autonomous coding\-agent runs with issue tracking and evidence of completed work\.

- **Setup:** Read SPEC\.md and Elixir implementation guidance; only adopt with CI/harness and tracker ready\.
- **Access and cost:** Compute, Tracker/agent/model usage costs separate; pricing not verified\.
- **License:** Apache License 2\.0
- **Suggested model effort:** High for bounded architecture integration; avoid adding it to an active simple solo project\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Workflow automation
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/openai/symphony>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>)

### [Paperclip](<https://github.com/paperclipai/paperclip>)

**What it is:** repo · both · Organize agent tasks, roles, execution tracking and budget visibility in a shared workspace\.

- **Setup:** Self\-host with documented Node CLI and adapter configuration; provide your own permitted provider credentials\.
- **Access and cost:** Public source; agent provider calls, hosting and optional integrations may cost\.
- **License:** MIT
- **Suggested model effort:** High
- **Limits / check first:** Avoid excessive autonomous roles, looping tasks or external spending; set approvals and explicit finish lines\. Default\-branch commit dated 2026\-12\-30\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/paperclipai/paperclip>) · [Source 2](<https://github.com/paperclipai/paperclip/blob/HEAD/README.md>) · [Source 3](<https://github.com/paperclipai/paperclip/commit/3f27081d379ddfbdecb6318d7a88fe8522c01c25>)

**Documented capabilities (missing = unknown):**

- Codex workflow: **yes** · README documents Codex harness test\-drive and providers\. (2026-12-30) · [Evidence 1](<https://github.com/paperclipai/paperclip/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/jastfan/github-trending/blob/main/archives/2026-12/2026-12-27.md>)

### [Paperless\-ngx](<https://github.com/paperless-ngx/paperless-ngx>)

**What it is:** repo · both · Self\-hosted searchable document archive with OCR and document classification\.

- **Setup:** Use documented container deployment plus storage and OCR settings\.
- **Access and cost:** Hosting/storage costs; local OCR can run without model API\.
- **License:** GNU General Public License v3\.0
- **Suggested model effort:** Deterministic indexing; do not duplicate a functioning private study library unnecessarily\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Privacy and productivity
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/paperless-ngx/paperless-ngx>)

### [Prefect](<https://github.com/prefecthq/prefect>)

**What it is:** repo · both · Python workflow orchestration for retryable data pipelines and scheduled processing\.

- **Setup:** Install Python package; define flows and workers\.
- **Access and cost:** Infrastructure and optional cloud pricing separate; not verified\.
- **License:** Apache License 2\.0
- **Suggested model effort:** Medium for first DAG and tests; no tokens for regular jobs\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Workflow automation
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/PrefectHQ/prefect>)

### [PromptHub](<https://github.com/neo466-eacc/obsidian-prompthub>)

**What it is:** repo · local · Collect and search your own prompts from multiple local coding\-agent histories\.

- **Setup:** Install desktop Obsidian plugin and choose specific source folders\.
- **Access and cost:** Public repository; check third\-party model, app, provider and hardware costs separately\. No purchase or setup performed\.
- **License:** MIT
- **Suggested model effort:** High
- **Limits / check first:** Index and mirrors are plaintext, redaction is best effort; do not sync or share sensitive history\. Community announcement is discovery evidence; no independent runtime or security audit\.
- **Tags:** community\-discovery, obsidian\-forum
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/neo466-eacc/obsidian-prompthub>) · [Source 2](<https://github.com/neo466-eacc/obsidian-prompthub/blob/main/README.md>) · [Source 3](<https://github.com/neo466-eacc/obsidian-prompthub/blob/main/LICENSE>) · [Source 4](<https://forum.obsidian.md/t/prompthub-collect-and-reuse-prompts-from-local-ai-coding-tools-in-obsidian/122873>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · README explicitly says free with no payment\-gated features\. (2026-12-30) · [Evidence 1](<https://github.com/neo466-eacc/obsidian-prompthub/blob/main/README.md>)
- Offline use: **yes** · README states no network requests/telemetry\. (2026-12-30) · [Evidence 1](<https://github.com/neo466-eacc/obsidian-prompthub/blob/main/README.md>)
- Mac compatibility: **yes** · README reports isolated host checks on Apple Silicon\. (2026-12-30) · [Evidence 1](<https://github.com/neo466-eacc/obsidian-prompthub/blob/main/README.md>)
- Codex workflow: **yes** · README lists Codex prompt history import\. (2026-12-30) · [Evidence 1](<https://github.com/neo466-eacc/obsidian-prompthub/blob/main/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://forum.obsidian.md/t/prompthub-collect-and-reuse-prompts-from-local-ai-coding-tools-in-obsidian/122873>)

### [restic](<https://github.com/restic/restic>)

**What it is:** repo · local · Encrypted, deduplicated backups with verifiable restores and multiple storage backends\.

- **Setup:** Install release binary; configure and test backup/restore to authorized target\.
- **Access and cost:** Backup disk/object\-storage costs separate\.
- **License:** BSD 2\-Clause "Simplified" License
- **Suggested model effort:** No model tokens needed; test a real restore before deleting originals\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Privacy and productivity
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/restic/restic>)

### [SearXNG](<https://github.com/searxng/searxng>)

**What it is:** repo · both · Self\-hosted metasearch aggregation; useful when users want more control over search requests\.

- **Setup:** Deploy official container/configuration; inspect external engines' behavior\.
- **Access and cost:** Hosting and upstream search\-provider requirements separate\.
- **License:** GNU Affero General Public License v3\.0
- **Suggested model effort:** No reasoning needed for normal search; privacy depends on deployment and providers\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Privacy and productivity
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/searxng/searxng>)

### [smolagents](<https://github.com/huggingface/smolagents>)

**What it is:** repo · local · Small framework for tool\-using agents and model integration; useful when a compact custom agent is genuinely needed\.

- **Setup:** Install Python package; configure backend and sandbox tool access\.
- **Access and cost:** Provider/model/hardware expenses separate\.
- **License:** Apache License 2\.0
- **Suggested model effort:** Medium for a small controlled agent; test tools and permissions\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Workflow automation
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/huggingface/smolagents>)

### [Syncthing](<https://github.com/syncthing/syncthing>)

**What it is:** repo · local · Peer\-to\-peer file synchronization between authorized devices\.

- **Setup:** Install official binaries; approve intended device and folder sharing\.
- **Access and cost:** Local disks/network costs; no subscription required by self\-hosted code\.
- **License:** Mozilla Public License 2\.0
- **Suggested model effort:** No model required; verify deletion/sync rules and keep backups separately\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Privacy and productivity
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/syncthing/syncthing>)

### [Temporal](<https://github.com/temporalio/temporal>)

**What it is:** repo · both · Durable workflow execution for long\-running jobs with failure recovery and event history\.

- **Setup:** Deploy Temporal service and integrate supported language SDK\.
- **Access and cost:** Infrastructure and hosted service pricing separate; not verified\.
- **License:** MIT License
- **Suggested model effort:** High for designing idempotency and failure semantics; deterministic runtime\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Workflow automation
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/temporalio/temporal>)

### [Yogurt](<https://github.com/frigadehq/yogurt>)

**What it is:** repo · local · Capture consented meetings, derive local transcripts and summaries without an account\.

- **Setup:** Official macOS install via brew install yogurt; Apple silicon macOS 14\.4\+ and at least 8 GB; Windows/Linux alternatives documented\.
- **Access and cost:** Free local MIT application\.
- **License:** MIT
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** Get recording consent; model downloads and optional sharing are separate from offline transcription\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, hacker\-news
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/FrigadeHQ/yogurt>) · [Source 2](<https://github.com/FrigadeHQ/yogurt/blob/HEAD/README.md>) · [Source 3](<https://github.com/FrigadeHQ/yogurt/blob/HEAD/LICENSE>) · [Source 4](<https://news.ycombinator.com/item?id=50454625>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · Free app and no account (2026-12-30) · [Evidence 1](<https://github.com/FrigadeHQ/yogurt/blob/HEAD/README.md>)
- Offline use: **yes** · Local offline transcription and summaries after setup (2026-12-30) · [Evidence 1](<https://github.com/FrigadeHQ/yogurt/blob/HEAD/README.md>)
- Mac compatibility: **yes** · Apple silicon macOS14\.4\+ (2026-12-30) · [Evidence 1](<https://github.com/FrigadeHQ/yogurt/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://news.ycombinator.com/item?id=50454625>)

## CAD &amp; engineering

### [build123d](<https://github.com/build123d/build123d>)

**What it is:** repo · local · Python\-native constructive solid modeling for reusable precision components and programmable assemblies\.

- **Setup:** Install Python/OpenCascade dependencies; follow documented algebra/builder examples\.
- **Access and cost:** Free local\.
- **License:** Apache\-2\.0\.
- **Suggested model effort:** Medium
- **Limits / check first:** Validate boolean operations and export tolerance; requires mechanical modeling knowledge\.
- **Tags:** general, CAD &amp; parametric modeling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/build123d/build123d>) · [Source 2](<https://github.com/build123d/build123d/blob/HEAD/README.md>) · [Source 3](<https://github.com/build123d/build123d/blob/HEAD/LICENSE>) · [Source 4](<https://x.com/everyonebpup/status/2137120456121409974>)

## Captions &amp; transcription

### [CuePair](<https://github.com/itsdways/cuepair>)

**What it is:** repo · local · Check two subtitle tracks for timing, coverage, pacing and bilingual glossary aliases\.

- **Setup:** Node\.js 20\+; no package installation\. From the repo, run node cuepair\.mjs examples/en\.srt examples/ne\.srt; use your own aligned SRT files locally\.
- **Access and cost:** Free local MIT source\.
- **License:** MIT
- **Suggested model effort:** Suggested: Medium for timing checks; High for language review\.
- **Limits / check first:** Timing and glossary matching do not establish translation accuracy\.
- **Tags:** community, local, verified source, Video &amp; captions
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/itsdways/cuepair>) · [Source 2](<https://github.com/itsdways/cuepair#readme>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · MIT\-licensed local CLI; no additional dependencies, accounts or uploads\. (2026-12-30) · [Evidence 1](<https://github.com/itsdways/cuepair#readme>)
- Offline use: **yes** · After obtaining the repo and Node\.js, the CLI reads local SRT files and reports locally; no dependencies or account required\. (2026-12-30) · [Evidence 1](<https://github.com/itsdways/cuepair#readme>)

### [faster\-whisper](<https://github.com/systran/faster-whisper>)

**What it is:** repo · local · CTranslate2 optimized transcription for faster batch SRT or clip annotation pipelines\.

- **Setup:** Python, CTranslate2 model; CUDA/cuDNN compatibility documented\.
- **Access and cost:** Free local; CPU or compatible NVIDIA GPU\.
- **License:** MIT\.
- **Suggested model effort:** Medium
- **Limits / check first:** Validate accuracy against actual audio; benchmark locally\.
- **Tags:** general, Speech recognition &amp; captions
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/SYSTRAN/faster-whisper>) · [Source 2](<https://github.com/SYSTRAN/faster-whisper/blob/HEAD/README.md>) · [Source 3](<https://github.com/SYSTRAN/faster-whisper/blob/HEAD/LICENSE>)

### [libass](<https://github.com/libass/libass>)

**What it is:** repo · local · Render ASS/SSA captions consistently in video pipelines and compatible players\.

- **Setup:** Use FFmpeg/player builds or libass integrations; set fonts\.
- **Access and cost:** Free local C library\.
- **License:** ISC\.
- **Suggested model effort:** Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\.
- **Limits / check first:** Font availability and subtitle shaping vary; check actual visual output including Devanagari\. README and repository identity checked; no installation, technical benchmark, or pricing verification performed\.
- **Tags:** general, Subtitle rendering, video &amp; editing, Video &amp; editing, Video &amp; motion graphics
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/libass/libass>) · [Source 2](<https://github.com/libass/libass/blob/HEAD/README.md>) · [Source 3](<https://github.com/libass/libass/blob/HEAD/COPYING>) · [Source 4](<https://github.com/libass/libass/blob/master/README.md>) · [Source 5](<https://github.com/libass/libass/blob/master/COPYING>)

### [pysubs2](<https://github.com/tkarabela/pysubs2>)

**What it is:** repo · local · Read/write/shift subtitle tracks and ASS/SRT/VTT\-style metadata in agent\-generated caption pipelines\.

- **Setup:** Python package\.
- **Access and cost:** Free local\.
- **License:** MIT\.
- **Suggested model effort:** Low
- **Limits / check first:** Not an ASR system; validate timings, line breaks and rendering separately\. README and repository identity checked; no installation, technical benchmark, or pricing verification performed\.
- **Tags:** general, Subtitle programming, video &amp; editing, Video &amp; editing, Video &amp; motion graphics
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/tkarabela/pysubs2>) · [Source 2](<https://github.com/tkarabela/pysubs2/blob/HEAD/README.md>) · [Source 3](<https://github.com/tkarabela/pysubs2/blob/HEAD/LICENSE.txt>) · [Source 4](<https://github.com/tkarabela/pysubs2/blob/master/README.md>) · [Source 5](<https://github.com/tkarabela/pysubs2/blob/master/LICENSE.txt>)

### [ShotReview Kit](<https://github.com/itsdways/shot-review-kit>)

**What it is:** repo · local · Inspect actual shot frames, time ranges, cut lists and source\-hash drift before editing a trailer\.

- **Setup:** Python 3\.10\+ and FFmpeg/ffprobe; run original synthetic demo first\.
- **Access and cost:** Free local MIT source; FFmpeg builds have their own license\.
- **License:** MIT
- **Suggested model effort:** Suggested: Medium for review; High for editorial reasoning\.
- **Limits / check first:** Not an editor and not evidence that declared gameplay footage is genuine\.
- **Tags:** community, local, verified source, Video &amp; captions
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/itsdways/shot-review-kit>)

### [Subtitle Edit](<https://github.com/subtitleedit/subtitleedit>)

**What it is:** repo · local · Subtitle text/timing editor, formats conversion, transcript correction and visual sync checks\.

- **Setup:** Platform\-specific releases; current README documents Mac builds and \.NET version caveats\.
- **Access and cost:** Free local desktop tool\.
- **License:** MIT current repository license; bundled dependencies separately licensed\.
- **Suggested model effort:** Low
- **Limits / check first:** Do not assume automatic translation or timing is correct; inspect final video\.
- **Tags:** general, Subtitle editing
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/SubtitleEdit/subtitleedit>) · [Source 2](<https://github.com/SubtitleEdit/subtitleedit/blob/HEAD/README.md>) · [Source 3](<https://github.com/SubtitleEdit/subtitleedit/blob/HEAD/LICENSE>)

### [Whisper](<https://github.com/openai/whisper>)

**What it is:** repo · local · Local multilingual ASR and translation to generate rough transcripts and subtitles from your own audio\.

- **Setup:** Python, FFmpeg, suitable Whisper model\.
- **Access and cost:** Free local; compute and storage\.
- **License:** MIT code and weights\.
- **Suggested model effort:** Medium \(suggested reasoning effort; not benchmarked\)
- **Limits / check first:** Transcripts can hallucinate or miss names; manually verify captions, especially Nepali\. Subtitle and voice QA, with manual review for pronunciation\.
- **Tags:** general, Speech recognition &amp; captions, Audio and speech, Audio, speech &amp; sound
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/openai/whisper>) · [Source 2](<https://github.com/openai/whisper/blob/HEAD/README.md>) · [Source 3](<https://github.com/openai/whisper/blob/HEAD/LICENSE>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · MIT code/model weights; local Python execution and compute\. (2026-12-30) · [Evidence 1](<https://github.com/openai/whisper/blob/HEAD/README.md>)
- Mac compatibility: **yes** · README provides Homebrew FFmpeg setup and Python usage\. (2026-12-30) · [Evidence 1](<https://github.com/openai/whisper/blob/HEAD/README.md>)

### [whisper\.cpp](<https://github.com/ggml-org/whisper.cpp>)

**What it is:** repo · local · Compact C/C\+\+ local transcription with quantized models; especially practical on Apple Silicon\.

- **Setup:** Build/package binary and model; Metal/Core ML paths available\.
- **Access and cost:** Free local\.
- **License:** MIT\.
- **Suggested model effort:** Medium
- **Limits / check first:** Different model sizes and quantization affect multilingual accuracy; check actual captions\.
- **Tags:** general, Speech recognition &amp; captions
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/ggml-org/whisper.cpp>) · [Source 2](<https://github.com/ggml-org/whisper.cpp/blob/HEAD/README.md>) · [Source 3](<https://github.com/ggml-org/whisper.cpp/blob/HEAD/LICENSE>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · MIT inference code, local model file required\. (2026-12-30) · [Evidence 1](<https://github.com/ggml-org/whisper.cpp/blob/HEAD/README.md>)
- Offline use: **yes** · Documented offline on\-device example; download a model first\. (2026-12-30) · [Evidence 1](<https://github.com/ggml-org/whisper.cpp/blob/HEAD/README.md>)
- Mac compatibility: **yes** · Intel/Arm macOS support, Metal/Core ML acceleration\. (2026-12-30) · [Evidence 1](<https://github.com/ggml-org/whisper.cpp/blob/HEAD/README.md>)
- Browser-based: **yes** · WebAssembly browser examples are documented\. (2026-12-30) · [Evidence 1](<https://github.com/ggml-org/whisper.cpp/blob/HEAD/README.md>)

### [WhisperX](<https://github.com/m-bain/whisperx>)

**What it is:** repo · unknown · Word\-level speech alignment and optional speaker diarization for video captions and interviews\.

- **Setup:** Python, faster\-whisper, compatible alignment model; diarization uses separately accessed models\.
- **Access and cost:** Free code; some checkpoint access needs account/token; GPU recommended\.
- **License:** BSD\-2\-Clause code; separately licensed Hugging Face alignment/diarization models\.
- **Suggested model effort:** High
- **Limits / check first:** Language\-specific alignment coverage and speaker labels imperfect; review manually\.
- **Tags:** general, Speech recognition &amp; captions
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/m-bain/whisperX>) · [Source 2](<https://github.com/m-bain/whisperX/blob/HEAD/README.md>) · [Source 3](<https://github.com/m-bain/whisperX/blob/HEAD/LICENSE>)

## Coding agents &amp; skills

### [Addy Osmani Agent Skills](<https://github.com/addyosmani/agent-skills>)

**What it is:** repo · local · Use scoped engineering and quality\-review guidance for coding agents, including test and release\-oriented tasks\.

- **Setup:** Review individual skill files and declared host install instructions before enabling\.
- **Access and cost:** Public source; host agent costs and model quota separate\.
- **License:** MIT
- **Suggested model effort:** Medium
- **Limits / check first:** Adopt one relevant skill, not all defaults; project\-specific evidence comes first\. Default\-branch commit dated 2026\-12\-29\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/addyosmani/agent-skills>) · [Source 2](<https://github.com/addyosmani/agent-skills/blob/HEAD/README.md>) · [Source 3](<https://github.com/addyosmani/agent-skills/commit/abeb209c43eb9fff62ab078d48c16d8d11d6257c>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/jastfan/github-trending/blob/main/archives/2026-12/2026-12-29.md>)

### [Agent Context Economy](<https://github.com/grafikerdem/agent-context-economy>)

**What it is:** repo · local · Reduce verbose codebase navigation and build/test output for coding\-agent sessions\.

- **Setup:** Review PowerShell or documented Unix wrapper scripts before enabling\.
- **Access and cost:** Public repository; check model licenses, hosting/hardware and optional provider fees before use\.
- **License:** MIT
- **Suggested model effort:** High
- **Limits / check first:** README and unarchived public repository verified; no installation or independent runtime benchmark\. Community discussion is discovery evidence, not a product\-quality endorsement\.
- **Tags:** community\-discovery, reddit, public repository
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/grafikerdem/agent-context-economy>) · [Source 2](<https://github.com/grafikerdem/agent-context-economy/blob/main/README.md>) · [Source 3](<https://github.com/grafikerdem/agent-context-economy/blob/main/LICENSE>) · [Source 4](<https://www.reddit.com/r/codex/comments/1ulrwi7>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · README includes macOS Bash wrappers\. (2026-12-30) · [Evidence 1](<https://github.com/grafikerdem/agent-context-economy/blob/main/README.md>)
- Codex workflow: **yes** · README explicitly supports Codex and documents usage\. (2026-12-30) · [Evidence 1](<https://github.com/grafikerdem/agent-context-economy/blob/main/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://www.reddit.com/r/codex/comments/1ulrwi7>)

### [Agent Rule Check](<https://github.com/itsdways/agent-rule-check>)

**What it is:** repo · local · Compare changed Git paths to a declared allowed scope and required files\.

- **Setup:** Clone; run documented CLI on a clean Git worktree\.
- **Access and cost:** Free local MIT source\.
- **License:** MIT
- **Suggested model effort:** Suggested: Medium for routine scoped edits; High for architecture review\.
- **Limits / check first:** Not a sandbox; ignored and preexisting/committed changes have limits\.
- **Tags:** community, local, verified source
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/itsdways/agent-rule-check>)

### [AGENTS\.md](<https://github.com/agentsmd/agents.md>)

**What it is:** repo · local · Open instruction\-file convention for repository\-specific build/test rules and concise architectural context\.

- **Setup:** Create one AGENTS\.md with meaningful project constraints and verification commands\.
- **Access and cost:** No AI API or hosting required to write instructions; repository license covers its own project\.
- **License:** MIT License
- **Suggested model effort:** Short specific instructions and one completion criterion; do not repeat a massive generic prompt pack\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Coding agents and skills
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/agentsmd/agents.md>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>)

### [AI\-DLC Workflows](<https://github.com/awslabs/aidlc-workflows>)

**What it is:** repo · local · Use staged software\-development guidance with explicit scope and human feedback checkpoints\.

- **Setup:** Review specific Markdown/agent workflow rules before using in a new project\.
- **Access and cost:** Free source; coding\-agent vendor costs separate\.
- **License:** MIT\-0
- **Suggested model effort:** Medium
- **Limits / check first:** Project ceremony can duplicate work and consume context; use only relevant steps\. Default\-branch commit dated 2026\-12\-29\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/awslabs/aidlc-workflows>) · [Source 2](<https://github.com/awslabs/aidlc-workflows/blob/HEAD/README.md>) · [Source 3](<https://github.com/awslabs/aidlc-workflows/commit/4b7f7f26736a05b7dc9fb479bc26746b699077de>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · README describes Codex and macOS support for workflow setup\. (2026-12-30) · [Evidence 1](<https://github.com/awslabs/aidlc-workflows/blob/HEAD/README.md>)
- Codex workflow: **yes** · README describes Codex and macOS support for workflow setup\. (2026-12-30) · [Evidence 1](<https://github.com/awslabs/aidlc-workflows/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/jastfan/github-trending/blob/main/archives/2026-12/2026-12-25.md>)

### [AIChat](<https://github.com/sigoden/aichat>)

**What it is:** repo · unknown · Use a terminal interface for model chat, shells and workflows\.

- **Setup:** Install CLI and set model configuration\.
- **Access and cost:** Public repository; check model licenses, hosting/hardware and optional provider fees before use\.
- **License:** See repository license text
- **Suggested model effort:** High
- **Limits / check first:** README and unarchived public repository verified; no installation or independent runtime benchmark\. Community discussion is discovery evidence, not a product\-quality endorsement\.
- **Tags:** community\-discovery, reddit, public repository
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/sigoden/aichat>) · [Source 2](<https://github.com/sigoden/aichat/blob/main/README.md>) · [Source 3](<https://www.reddit.com/r/LocalLLaMA/comments/1oclug7>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · README lists prebuilt macOS binaries\. (2026-12-30) · [Evidence 1](<https://github.com/sigoden/aichat/blob/main/README.md>)
- Browser-based: **yes** · README documents web application\. (2026-12-30) · [Evidence 1](<https://github.com/sigoden/aichat/blob/main/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://www.reddit.com/r/LocalLLaMA/comments/1oclug7>)

### [Aider](<https://github.com/aider-ai/aider>)

**What it is:** repo · local · Git\-aware conversational pair programming and focused edits in the terminal\.

- **Setup:** Install Python CLI; connect model backend and work in a Git checkout\.
- **Access and cost:** Provider/API or local inference expenses separate\.
- **License:** Apache License 2\.0
- **Suggested model effort:** Small/medium model for mechanical edits; stronger model for architecture\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Coding agents and skills
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/Aider-AI/aider>)

### [Anthropic Skills](<https://github.com/anthropics/skills>)

**What it is:** repo · local · Official task skill examples and source folders; review compatibility with the target agent before using\.

- **Setup:** Inspect selected skill manifest, dependencies and license; import only task\-specific resources using the supported workflow\.
- **Access and cost:** Individual licenses may differ; referenced models/services billed independently\.
- **License:** Many individual skills including the four current document examples are Apache\-2\.0; check each skill license/dependency rather than assume blanket licensing\.
- **Suggested model effort:** Use specific useful skill only, not an entire broad bundle\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Coding agents and skills
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/anthropics/skills>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>)

### [Awesome GameDev Agent Skills](<https://github.com/gamedev-skills/awesome-gamedev-agent-skills>)

**What it is:** repo · unknown · Routes a coding agent to engine\-specific guidance for implementation and iterative playtests\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Public source; 82 listed skills
- **License:** Apache\-2\.0
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Select the small set relevant to the existing engine, not every skill\.
- **Tags:** general, Agent workflows and game engines
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/gamedev-skills/awesome-gamedev-agent-skills>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>)

### [Be4fter](<https://github.com/timeqx/be4fter>)

**What it is:** repo · local · Record local project goals and verify progress against deterministic checkpoint evidence\.

- **Setup:** npm install \-g be4fter@0\.4\.1 or build Rust CLI; use documented init/checkpoint flow\.
- **Access and cost:** MIT CLI; local deterministic commands require no model payment\.
- **License:** MIT
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** A checkpoint is only as good as the acceptance criteria and evidence supplied\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, dev\-community
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/timeqx/Be4fter>) · [Source 2](<https://github.com/timeqx/Be4fter/blob/HEAD/README.md>) · [Source 3](<https://github.com/timeqx/Be4fter/blob/HEAD/LICENSE>) · [Source 4](<https://dev.to/timeqx/be4fter-for-ai-assisted-development-vibe-coding-3j2h>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · Deterministic CLI no model calls (2026-12-30) · [Evidence 1](<https://github.com/timeqx/Be4fter/blob/HEAD/README.md>)
- Offline use: **yes** · Local Git checkpoints without server or model calls (2026-12-30) · [Evidence 1](<https://github.com/timeqx/Be4fter/blob/HEAD/README.md>)
- Mac compatibility: **yes** · macOS support documented (2026-12-30) · [Evidence 1](<https://github.com/timeqx/Be4fter/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://dev.to/timeqx/be4fter-for-ai-assisted-development-vibe-coding-3j2h>)

### [Chat Project Router](<https://github.com/claudio-nuzzo/chat-project-router>)

**What it is:** repo · local · Offer project organization suggestions when conversations become ongoing work\.

- **Setup:** Review skill instructions and add to a compatible host\.
- **Access and cost:** Public repository; check third\-party model, app, provider and hardware costs separately\. No purchase or setup performed\.
- **License:** MIT
- **Suggested model effort:** Medium
- **Limits / check first:** Skill cannot guarantee ability to list or move chats; host permissions matter\. Community announcement is discovery evidence; no independent runtime or security audit\.
- **Tags:** community\-discovery, openai\-community
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/claudio-nuzzo/chat-project-router>) · [Source 2](<https://github.com/claudio-nuzzo/chat-project-router/blob/main/README.md>) · [Source 3](<https://github.com/claudio-nuzzo/chat-project-router/blob/main/LICENSE>) · [Source 4](<https://community.openai.com/t/chat-project-router-an-open-source-skill-for-suggesting-projects-in-codex/1437396>)

**Documented capabilities (missing = unknown):**

- Codex workflow: **yes** · README documents Codex installation and invocation\. (2026-12-30) · [Evidence 1](<https://github.com/claudio-nuzzo/chat-project-router/blob/main/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://community.openai.com/t/chat-project-router-an-open-source-skill-for-suggesting-projects-in-codex/1437396>)

### [Claude Agent SDK Python](<https://github.com/anthropics/claude-agent-sdk-python>)

**What it is:** repo · local · Programmatically build and supervise Claude\-powered agent workflows from Python\.

- **Setup:** Install official SDK, authenticate, specify bounded tools and permissions\.
- **Access and cost:** SDK license separate from Anthropic model/API usage\.
- **License:** MIT repository code, with use of the SDK governed by Anthropic Commercial Terms except separately licensed specific components/dependencies\.
- **Suggested model effort:** Medium prototype; High only for complex tool boundary and failure handling\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Agent SDK and orchestration
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/anthropics/claude-agent-sdk-python>) · [Source 2](<https://github.com/anthropics/claude-agent-sdk-python#license-and-terms>) · [Source 3](<https://x.com/everyonebpup/status/2137120456121409974>)

### [Claude Agent SDK TypeScript](<https://github.com/anthropics/claude-agent-sdk-typescript>)

**What it is:** repo · local · TypeScript integration reference for Claude Agent SDK workflows; alternative if your application is JavaScript native\.

- **Setup:** Follow official TypeScript SDK setup; grant only required tools\.
- **Access and cost:** SDK or example license separate from provider usage\.
- **License:** Use governed by Anthropic Commercial Terms, except separately licensed specific components\. Public examples/changelog/issue repo is not an open\-license product SDK source tree\.
- **Suggested model effort:** Choose Python OR JavaScript SDK by existing project stack, not both\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Agent SDK and orchestration
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/anthropics/claude-agent-sdk-typescript>) · [Source 2](<https://github.com/anthropics/claude-agent-sdk-typescript/blob/main/LICENSE.md>) · [Source 3](<https://x.com/everyonebpup/status/2137120456121409974>)

### [Claude Code](<https://github.com/anthropics/claude-code>)

**What it is:** repo · local · Terminal coding\-agent alternative useful for independent critique or projects already using Claude\.

- **Setup:** Install the official Claude Code application/CLI; authenticate with supported account/API\.
- **Access and cost:** Public companion repository does not establish an open\-source product license\. Provider plan/API limits apply separately\.
- **License:** All rights reserved; use subject to Anthropic Commercial Terms of Service\. Public issue/docs repo does not make the product open source\.
- **Suggested model effort:** Use only if project/model comparison warrants a switch; not a required second subscription\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Coding agents and skills
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/anthropics/claude-code>) · [Source 2](<https://github.com/anthropics/claude-code/blob/main/LICENSE.md>) · [Source 3](<https://x.com/everyonebpup/status/2137120456121409974>)

### [Claude Plugins Official](<https://github.com/anthropics/claude-plugins-official>)

**What it is:** repo · local · Repository hosts Anthropic\-owned Claude plugins; official README says third\-party marketplace list is being phased out in favor of Claude plugin directory\.

- **Setup:** Select relevant Anthropic\-owned plugin using official supported workflow\. Current full plugin discovery is in the Claude plugin directory; inspect plugin access\.
- **Access and cost:** Plugin/submodule terms and attached services may differ; no blanket claim about fees\.
- **License:** Apache License 2\.0
- **Suggested model effort:** Use only for Claude Code projects with demonstrated capability gap\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Coding agents and skills
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/anthropics/claude-plugins-official>) · [Source 2](<https://github.com/anthropics/claude-plugins-official/blob/main/LICENSE>) · [Source 3](<https://x.com/everyonebpup/status/2137120456121409974>)

### [Cline](<https://github.com/cline/cline>)

**What it is:** repo · local · IDE coding assistant with tool use, reviewable changes and browser/terminal workflows\.

- **Setup:** Install supported official extension or CLI and configure the chosen model\.
- **Access and cost:** Provider/API expenses separate; hosted pricing not verified\.
- **License:** Apache License 2\.0
- **Suggested model effort:** Interactive Medium by default; High when tracing difficult failures\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Coding agents and skills
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/cline/cline>)

### [Cloudflare Skills](<https://github.com/cloudflare/skills>)

**What it is:** repo · local · Provider\-maintained development guidance and task skills for Cloudflare products\.

- **Setup:** Select specific applicable skill and inspect current deployment documentation\.
- **Access and cost:** Cloudflare product quotas and billing separate; not verified here\.
- **License:** Apache License 2\.0
- **Suggested model effort:** Use only if existing project uses Cloudflare product; avoid shifting hosting without evidence\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Coding agents and skills
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/cloudflare/skills>)

### [CodeRelay](<https://github.com/aymanahsan/coderelay>)

**What it is:** repo · both · Coordinate team handoffs by pinning task contracts to Git revisions and agent contexts\.

- **Setup:** Follow documented Mac/Linux/Windows packages or inspected source; connect supported existing agent CLI\.
- **Access and cost:** MIT source; own model subscription and team hub costs separate\.
- **License:** MIT
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** Some binaries are unsigned; review source and require consent for cross\-developer handoffs or merges\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, dev\-community
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/AymanAhsan/CodeRelay>) · [Source 2](<https://github.com/AymanAhsan/CodeRelay/blob/HEAD/README.md>) · [Source 3](<https://github.com/AymanAhsan/CodeRelay/blob/HEAD/LICENSE>) · [Source 4](<https://dev.to/emberman/i-built-an-open-source-tool-that-lets-ai-coding-agents-collaborate-across-developers-25bo>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · macOS packages documented (2026-12-30) · [Evidence 1](<https://github.com/AymanAhsan/CodeRelay/blob/HEAD/README.md>)
- Codex workflow: **yes** · Works with signed\-in Codex (2026-12-30) · [Evidence 1](<https://github.com/AymanAhsan/CodeRelay/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://dev.to/emberman/i-built-an-open-source-tool-that-lets-ai-coding-agents-collaborate-across-developers-25bo>)

### [Codex CLI](<https://github.com/openai/codex>)

**What it is:** repo · local · Terminal coding agent with repository awareness, edits, tests and task execution; use for an existing project rather than spawning a new workflow\.

- **Setup:** Install official Codex CLI; authenticate with ChatGPT or API as supported\.
- **Access and cost:** Client source license is separate from OpenAI account, usage limits and API billing\.
- **License:** Apache License 2\.0
- **Suggested model effort:** Astra Medium/Standard by default; High for bounded difficult debugging\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Coding agents and skills
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/openai/codex>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) · [Source 3](<https://github.com/openai/codex/blob/HEAD/README.md>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · Official CLI has Mac installer instructions\. (2026-12-30) · [Evidence 1](<https://github.com/openai/codex/blob/HEAD/README.md>)
- Codex workflow: **yes** · Official Codex CLI; account/model usage terms separate\. (2026-12-30) · [Evidence 1](<https://github.com/openai/codex/blob/HEAD/README.md>)

### [Codex Desktop Auto Title](<https://github.com/jinxlori/codex-desktop-auto-title>)

**What it is:** repo · local · Rename stale task titles at deliberate milestones in a local Codex desktop session\.

- **Setup:** Inspect plugin source and install only in intended Codex environment\.
- **Access and cost:** Public repository; check third\-party model, app, provider and hardware costs separately\. No purchase or setup performed\.
- **License:** MIT
- **Suggested model effort:** Medium
- **Limits / check first:** Independent tool runs a hook; trust and inspect behavior first\. Community announcement is discovery evidence; no independent runtime or security audit\.
- **Tags:** community\-discovery, openai\-community
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/jinxlori/codex-desktop-auto-title>) · [Source 2](<https://github.com/JinxLori/codex-desktop-auto-title>) · [Source 3](<https://github.com/JinxLori/codex-desktop-auto-title/blob/main/README.md>) · [Source 4](<https://github.com/JinxLori/codex-desktop-auto-title/blob/main/LICENSE>) · [Source 5](<https://community.openai.com/t/codex-session-title-updater-for-windows/1428883>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **no** · Current documented platform is Windows only\. (2026-12-30) · [Evidence 1](<https://github.com/JinxLori/codex-desktop-auto-title/blob/main/README.md>)
- Codex workflow: **yes** · README documents Windows Codex Desktop integration\. (2026-12-30) · [Evidence 1](<https://github.com/JinxLori/codex-desktop-auto-title/blob/main/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://community.openai.com/t/codex-session-title-updater-for-windows/1428883>)

### [Codex Prediction Archive](<https://github.com/wzhs-114/codex-prediction-archive>)

**What it is:** repo · local · Keep suggested next\-message text accessible without deleting an existing draft\.

- **Setup:** See portable Windows companion setup and inspect data access\.
- **Access and cost:** Public repository; check third\-party model, app, provider and hardware costs separately\. No purchase or setup performed\.
- **License:** MIT
- **Suggested model effort:** Medium
- **Limits / check first:** Windows only; unofficial companion; review local session access\. Community announcement is discovery evidence; no independent runtime or security audit\.
- **Tags:** community\-discovery, openai\-community
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/wzhs-114/codex-prediction-archive>) · [Source 2](<https://github.com/wzhs-114/codex-prediction-archive/blob/main/README.md>) · [Source 3](<https://github.com/wzhs-114/codex-prediction-archive/blob/main/LICENSE>) · [Source 4](<https://community.openai.com/t/i-used-codex-to-build-a-little-tool-for-codex/1449346>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **no** · Current documented platform is Windows only\. (2026-12-30) · [Evidence 1](<https://github.com/wzhs-114/codex-prediction-archive/blob/main/README.md>)
- Codex workflow: **yes** · README describes companion for Codex prediction suggestions\. (2026-12-30) · [Evidence 1](<https://github.com/wzhs-114/codex-prediction-archive/blob/main/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://community.openai.com/t/i-used-codex-to-build-a-little-tool-for-codex/1449346>)

### [CodexLoop](<https://github.com/kunkunzhishan/codexloop>)

**What it is:** repo · unknown · Maintain a local checklist and review log for multi\-stage Codex CLI tasks\.

- **Setup:** Review loop controller, define a budget and set stop criteria\.
- **Access and cost:** Public repository; check third\-party model, app, provider and hardware costs separately\. No purchase or setup performed\.
- **License:** MIT
- **Suggested model effort:** Medium
- **Limits / check first:** Autonomous repetitive loops risk token waste and unintended shell actions; approvals and finite limits essential\. Community announcement is discovery evidence; no independent runtime or security audit\.
- **Tags:** community\-discovery, openai\-community
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/kunkunzhishan/codexloop>) · [Source 2](<https://github.com/kunkunzhishan/codexloop/blob/main/README.md>) · [Source 3](<https://github.com/kunkunzhishan/codexloop/blob/main/LICENSE>) · [Source 4](<https://community.openai.com/t/experimenting-with-codex-deciding-its-own-next-steps/1380898>)

**Documented capabilities (missing = unknown):**

- Codex workflow: **yes** · README describes local Codex CLI console\. (2026-12-30) · [Evidence 1](<https://github.com/kunkunzhishan/codexloop/blob/main/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://community.openai.com/t/experimenting-with-codex-deciding-its-own-next-steps/1380898>)

### [Compound Engineering Plugin](<https://github.com/everyinc/compound-engineering-plugin>)

**What it is:** repo · local · Reference planned implementation, review and lesson\-capture workflows for coding agents\.

- **Setup:** Inspect selected plugin skills rather than installing whole set by default\.
- **Access and cost:** Free source; agent and other requested tool use separate\.
- **License:** MIT
- **Suggested model effort:** Medium
- **Limits / check first:** Keep stable project instructions; evidence that generic workflow packs help is task\-dependent\. Default\-branch commit dated 2026\-12\-30\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/everyinc/compound-engineering-plugin>) · [Source 2](<https://github.com/EveryInc/compound-engineering-plugin>) · [Source 3](<https://github.com/EveryInc/compound-engineering-plugin/blob/HEAD/README.md>) · [Source 4](<https://github.com/EveryInc/compound-engineering-plugin/commit/0352f7cf2ca479365503629f964d7b67432e6375>)

**Documented capabilities (missing = unknown):**

- Codex workflow: **yes** · README explicitly names Codex integration\. (2026-12-30) · [Evidence 1](<https://github.com/EveryInc/compound-engineering-plugin/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/jastfan/github-trending/blob/main/archives/2026-12/2026-12-13.md>)

### [Context Mode](<https://github.com/mksglu/context-mode>)

**What it is:** repo · both · Capture large tool outputs and search local indexed context instead of repeatedly inserting raw output\.

- **Setup:** Node24\.15\+; install using documented Codex plugin workflow and review sandbox boundaries\.
- **Access and cost:** Free local plugin; Elastic License 2\.0 source\-available, not permissive OSS; optional hosted gateway separate\.
- **License:** Elastic License 2\.0 \(source\-available\)
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** May omit relevant detail; verify raw evidence when critical, and never treat reported token reductions as guaranteed\. Primary documentation reviewed; runtime and performance not independently tested\. Claims about token savings are publisher benchmarks, not universal; real issue reports document potential startup and hook conflicts\. Default\-branch commit dated 2026\-12\-30\.
- **Tags:** community, dev\-community, general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/mksglu/context-mode>) · [Source 2](<https://github.com/mksglu/context-mode/blob/HEAD/README.md>) · [Source 3](<https://github.com/mksglu/context-mode/blob/HEAD/LICENSE>) · [Source 4](<https://dev.to/noor4tech/context-mode-keep-tool-output-out-of-your-agent-context-window-569k>) · [Source 5](<https://raw.githubusercontent.com/mksglu/context-mode/HEAD/LICENSE>) · [Source 6](<https://github.com/mksglu/context-mode/commit/a83ffa2990c9edf24938900ad706f21929f4cdfa>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · Free local plugin\. Current upstream README says free local plugin works offline after installation; describes Codex and cross\-platform hook checks\. (2026-12-30) · [Evidence 1](<https://github.com/mksglu/context-mode/blob/HEAD/README.md>)
- Offline use: **yes** · Local plugin works offline after installation\. Current upstream README says free local plugin works offline after installation; describes Codex and cross\-platform hook checks\. (2026-12-30) · [Evidence 1](<https://github.com/mksglu/context-mode/blob/HEAD/README.md>)
- Mac compatibility: **yes** · Current upstream README says free local plugin works offline after installation; describes Codex and cross\-platform hook checks\. (2026-12-30) · [Evidence 1](<https://github.com/mksglu/context-mode/blob/HEAD/README.md>)
- Codex workflow: **yes** · Codex plugin documented\. Current upstream README says free local plugin works offline after installation; describes Codex and cross\-platform hook checks\. (2026-12-30) · [Evidence 1](<https://github.com/mksglu/context-mode/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://dev.to/noor4tech/context-mode-keep-tool-output-out-of-your-agent-context-window-569k>) · [Discussion 2](<https://github.com/anthropics/claude-code/issues/31279>)

### [Continue](<https://github.com/continuedev/continue>)

**What it is:** repo · local · IDE and agent workflows with configurable model and code context\.

- **Setup:** Install official editor/CLI integration and configure the chosen provider\.
- **Access and cost:** Model/API or optional hosted products separate; pricing not verified\.
- **License:** Apache License 2\.0
- **Suggested model effort:** Routine Medium; use focused source context and tests\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Coding agents and skills
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/continuedev/continue>)

### [CrewAI](<https://github.com/crewaiinc/crewai>)

**What it is:** repo · local · Task and multi\-agent orchestration framework for defined workflows with separate responsibilities\.

- **Setup:** Install Python package and configure provider; keep tasks independent and explicit\.
- **Access and cost:** Provider usage, compute and hosted plans separate; price not verified\.
- **License:** MIT License
- **Suggested model effort:** Use only where independent parallel work is actually valuable; not a performance guarantee\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Agent SDK and orchestration
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/crewAIInc/crewAI>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>)

### [ECC](<https://github.com/affaan-m/ecc>)

**What it is:** repo · local · Find agent harness components for memory, project conventions and review, then compare selected additions against baseline\.

- **Setup:** Repository offers configurable skills and platform\-specific instructions; inspect isolated installation choices\.
- **Access and cost:** Free public source; model usage and third\-party tools remain separate\.
- **License:** MIT
- **Suggested model effort:** High
- **Limits / check first:** Do not apply an entire agent harness uncritically; broad packs may increase context and reduce task performance\. Default\-branch commit dated 2026\-12\-28\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/affaan-m/ecc>) · [Source 2](<https://github.com/affaan-m/ECC>) · [Source 3](<https://github.com/affaan-m/ECC/blob/HEAD/README.md>) · [Source 4](<https://github.com/affaan-m/ECC/commit/b5aa19e15c8fd370319ea22f8d1104d42aa0af34>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/jastfan/github-trending/blob/main/archives/2026-12/2026-12-29.md>)

### [Gemini Skills](<https://github.com/google-gemini/gemini-skills>)

**What it is:** repo · local · Google\-maintained skill resources for supported Gemini workflows; useful as an alternative reference\.

- **Setup:** Review target skill and official installation instructions; adapt only when compatible\.
- **Access and cost:** Individual resources/tool/model terms separate; pricing not verified\.
- **License:** Apache License 2\.0
- **Suggested model effort:** Small task\-specific skill or no skill; avoid importing conflicting guidance\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Coding agents and skills
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/google-gemini/gemini-skills>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>)

### [GitHub Spec Kit](<https://github.com/github/spec-kit>)

**What it is:** repo · local · Structured specification\-driven workflow for defining feature requirements and acceptance criteria in an existing repository\.

- **Setup:** Use the official initialization flow on a separate test branch; choose compatible agent integration\.
- **Access and cost:** Code/templates licensing separate from coding\-agent usage\.
- **License:** MIT License
- **Suggested model effort:** Good for ambiguous multi\-step features; avoid heavy spec process on simple edits\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Coding agents and skills
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/github/spec-kit>)

### [godogen](<https://github.com/htdt/godogen>)

**What it is:** repo · unknown · Guide an agent through Godot\-based game and scene creation\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Public repository metadata verified December 30, 2026
- **License:** MIT
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Confirm compatible Godot version and test actual packaged game\.
- **Tags:** general, Game engines and agent workflows
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/htdt/godogen>) · [Source 2](<https://x.com/renproton/status/2134008163154403406>)

### [gptme](<https://github.com/gptme/gptme>)

**What it is:** repo · unknown · Run an interactive command\-line assistant with tools for code and files\.

- **Setup:** Install CLI and select permitted tools/model\.
- **Access and cost:** Public repository; check model licenses, hosting/hardware and optional provider fees before use\.
- **License:** MIT
- **Suggested model effort:** High
- **Limits / check first:** README and unarchived public repository verified; no installation or independent runtime benchmark\. Community discussion is discovery evidence, not a product\-quality endorsement\.
- **Tags:** community\-discovery, reddit, public repository
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/gptme/gptme>) · [Source 2](<https://github.com/gptme/gptme/blob/master/README.md>) · [Source 3](<https://github.com/gptme/gptme/blob/master/LICENSE>) · [Source 4](<https://www.reddit.com/r/LocalLLaMA/comments/1oclug7>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · README release notes document desktop Mac app\. (2026-12-30) · [Evidence 1](<https://github.com/gptme/gptme/blob/master/README.md>)
- Codex workflow: **yes** · README release notes explicitly document Codex cross\-harness memory integration\. (2026-12-30) · [Evidence 1](<https://github.com/gptme/gptme/blob/master/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://www.reddit.com/r/LocalLLaMA/comments/1oclug7>)

### [gstack](<https://github.com/garrytan/gstack>)

**What it is:** repo · local · Task\-oriented coding and product\-review skills for an agent workflow; useful as a candidate for selective review practices\.

- **Setup:** Current README lists Codex CLI support\. Review install script/hooks and opt\-in cross\-model review \(which can send source/plan to another provider\) before installing\.
- **Access and cost:** Repository license does not cover model/tool expenses\.
- **License:** MIT License
- **Suggested model effort:** Only selective adoption; no universal speed, quality or token\-savings claim\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Coding agents and skills
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/garrytan/gstack>)

### [Hermes Agent](<https://github.com/nousresearch/hermes-agent>)

**What it is:** repo · unknown · Run a model\-connected assistant for long\-running tool workflows\.

- **Setup:** Install agent and configure provider and tool permissions\.
- **Access and cost:** Public repository; check model licenses, hosting/hardware and optional provider fees before use\.
- **License:** MIT
- **Suggested model effort:** High
- **Limits / check first:** README and unarchived public repository verified; no installation or independent runtime benchmark\. Community discussion is discovery evidence, not a product\-quality endorsement\.
- **Tags:** community\-discovery, reddit, public repository
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/nousresearch/hermes-agent>) · [Source 2](<https://github.com/NousResearch/hermes-agent>) · [Source 3](<https://github.com/NousResearch/hermes-agent/blob/main/README.md>) · [Source 4](<https://github.com/NousResearch/hermes-agent/blob/main/LICENSE>) · [Source 5](<https://www.reddit.com/r/LocalLLaMA/comments/1x80ci1>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · README includes macOS installation and app\. (2026-12-30) · [Evidence 1](<https://github.com/NousResearch/hermes-agent/blob/main/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://www.reddit.com/r/LocalLLaMA/comments/1x80ci1>)

### [Kilo Code](<https://github.com/kilo-org/kilocode>)

**What it is:** repo · unknown · Integrate model\-assisted coding into an editor workflow\.

- **Setup:** Install extension/CLI with chosen provider configuration\.
- **Access and cost:** Public repository; check model licenses, hosting/hardware and optional provider fees before use\.
- **License:** MIT
- **Suggested model effort:** High
- **Limits / check first:** README and unarchived public repository verified; no installation or independent runtime benchmark\. Community discussion is discovery evidence, not a product\-quality endorsement\.
- **Tags:** community\-discovery, reddit, public repository
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/kilo-org/kilocode>) · [Source 2](<https://github.com/Kilo-Org/kilocode>) · [Source 3](<https://github.com/Kilo-Org/kilocode/blob/main/README.md>) · [Source 4](<https://github.com/Kilo-Org/kilocode/blob/main/LICENSE>) · [Source 5](<https://www.reddit.com/r/LocalLLaMA/comments/1x80ci1>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://www.reddit.com/r/LocalLLaMA/comments/1x80ci1>)

### [Matt Pocock Engineering Skills](<https://github.com/mattpocock/skills>)

**What it is:** repo · local · Choose task\-specific workflows for defining issues, debugging, architecture and automated software development\.

- **Setup:** Inspect selected skill definitions and install only those compatible with the chosen agent\.
- **Access and cost:** Public skill source; underlying coding agent needs its normal access and quota\.
- **License:** MIT
- **Suggested model effort:** Medium
- **Limits / check first:** Too many generic process rules can add context or conflict with project instructions; benchmark a selected skill\. Default\-branch commit dated 2026\-12\-28\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/mattpocock/skills>) · [Source 2](<https://github.com/mattpocock/skills/blob/HEAD/README.md>) · [Source 3](<https://github.com/mattpocock/skills/commit/558baad362af1352fb24c7998d758ba15ed8d581>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/jastfan/github-trending/blob/main/archives/2026-12/2026-12-29.md>)

### [MemDSL](<https://github.com/liyuan1992/memdsl>)

**What it is:** repo · local · Represent long\-term project rules and decisions as a reviewable structured language instead of free\-form memory\.

- **Setup:** Python with optional stdio MCP adapter; keep rules in source\-controlled files if suitable\.
- **Access and cost:** Free local source; model or host usage separate\.
- **License:** MIT code; specification CC BY 4\.0 \(upstream README\)
- **Suggested model effort:** Medium
- **Limits / check first:** Schema enforcement only applies when consuming agents actually follow and validate records; review generated decisions\. Default\-branch commit dated 2026\-12\-22\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/liyuan1992/memdsl>) · [Source 2](<https://github.com/Liyuan1992/memdsl>) · [Source 3](<https://github.com/Liyuan1992/memdsl/blob/HEAD/README.md>) · [Source 4](<https://github.com/Liyuan1992/memdsl/commit/e1fbbcc1482297a0e2b52219c281afb9c617b1b9>)

**Documented capabilities (missing = unknown):**

- Codex workflow: **yes** · Creator Codex discussion and README describe stdio MCP workflow\. (2026-12-30) · [Evidence 1](<https://github.com/Liyuan1992/memdsl/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/openai/codex/discussions/42277>)

### [Microsoft Agent Framework](<https://github.com/microsoft/agent-framework>)

**What it is:** repo · local · Current Microsoft\-recommended successor for new work to AutoGen, with SDK and agent/workflow abstractions\.

- **Setup:** Choose Python or \.NET setup as appropriate; tests with existing model and tools\.
- **Access and cost:** Library license separate from selected model/Azure/hosting costs\.
- **License:** MIT License
- **Suggested model effort:** Medium for first local proof; complex workflow High only when warranted\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Agent SDK and orchestration
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/microsoft/agent-framework>)

### [Modern Web Guidance](<https://github.com/googlechrome/modern-web-guidance>)

**What it is:** repo · local · Give coding agents current browser\-platform guidance and scan old frontend code for obsolete patterns\.

- **Setup:** Node 22\+; run npx modern\-web\-guidance@latest install; review the skills and legacy\-scan output\.
- **Access and cost:** Apache code; local tool, model and dependency costs separate\.
- **License:** Apache\-2\.0
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** Check compatibility and fallbacks on actual target browsers; modern APIs are not universally supported\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, hacker\-news
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/GoogleChrome/modern-web-guidance>) · [Source 2](<https://github.com/GoogleChrome/modern-web-guidance/blob/HEAD/README.md>) · [Source 3](<https://github.com/GoogleChrome/modern-web-guidance/blob/HEAD/LICENSE>) · [Source 4](<https://news.ycombinator.com/item?id=50443812>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://news.ycombinator.com/item?id=50443812>)

### [OpenAI Agents SDK Python](<https://github.com/openai/openai-agents-python>)

**What it is:** repo · local · Build structured agent workflows with tools, handoffs and tracing in Python\.

- **Setup:** Install official Python package, configure API/provider and narrow tool access\.
- **Access and cost:** SDK code license separate from API calls, compute and storage\.
- **License:** MIT License
- **Suggested model effort:** Medium for bounded single\-agent prototype; stronger reasoning for evaluated hard tasks only\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Agent SDK and orchestration
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/openai/openai-agents-python>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>)

### [OpenAI Agents SDK TypeScript](<https://github.com/openai/openai-agents-js>)

**What it is:** repo · local · Agent workflows, handoffs, guardrails and tools in TypeScript/JavaScript applications\.

- **Setup:** Install official package in existing JS application; test each action on controlled inputs\.
- **Access and cost:** SDK license separate from model/realtime/service charges\.
- **License:** MIT License
- **Suggested model effort:** Choose if existing application is JavaScript; start with one agent rather than over\-orchestrating\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Agent SDK and orchestration
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/openai/openai-agents-js>)

### [OpenAI Plugins](<https://github.com/openai/plugins>)

**What it is:** repo · local · Current Codex plugin examples for skills, MCP, web/iOS/macOS app development and other workflows\. Official successor to the old Skills catalog\.

- **Setup:** Select a specific official plugin or follow the Build Plugins guide for a skill\-only plugin; review manifest and permissions\.
- **Access and cost:** Check the selected plugin terms and attached service costs; repository\-wide license not asserted\.
- **License:** No blanket license confirmed from repository metadata; inspect individual plugin files and applicable conditions\.
- **Suggested model effort:** Medium to adapt one plugin, deterministic tools for repeated steps\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Coding agents and skills
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/openai/plugins>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) · [Source 3](<https://github.com/openai/plugins/blob/HEAD/README.md>)

**Documented capabilities (missing = unknown):**

- Codex workflow: **yes** · Official repository contains Codex plugin examples and manifests\. (2026-12-30) · [Evidence 1](<https://github.com/openai/plugins/blob/HEAD/README.md>)

### [OpenAI Skills](<https://github.com/openai/skills>)

**What it is:** repo · local · Historical Codex skill catalog: official README now marks it deprecated and points to openai/plugins for current examples\.

- **Setup:** Use openai/plugins and official plugin\-building docs for new work; inspect old skills only for legacy compatibility\.
- **Access and cost:** Review individual skill LICENSE\.txt and any referenced tool/service terms\.
- **License:** Individual skills have their own LICENSE\.txt; no blanket repository\-wide license\.
- **Suggested model effort:** No reasoning model required to read a skill; keep instructions small and validate outcomes\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Coding agents and skills
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/openai/skills>) · [Source 2](<https://github.com/openai/skills#license>) · [Source 3](<https://x.com/everyonebpup/status/2137120456121409974>)

### [OpenCode](<https://github.com/anomalyco/opencode>)

**What it is:** repo · local · Terminal agent alternative for provider/model flexibility and editor\-integrated development\.

- **Setup:** Install official CLI; configure a supported provider/model\.
- **Access and cost:** Model provider charges or local hardware are separate from the CLI\.
- **License:** MIT License
- **Suggested model effort:** Medium for routine edits, stronger model only when failing tests require it\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Coding agents and skills
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/anomalyco/opencode>)

### [OpenFactory](<https://github.com/agentlylabs/openfactory>)

**What it is:** repo · local · Coordinate builder/tester/reviewer agents using existing signed\-in terminal harnesses\.

- **Setup:** npm install \-g @agentlylabs/openfactory; configure a reviewed agent pipeline and merge rules\.
- **Access and cost:** MIT code; existing model quota/plan not additional free credits\.
- **License:** MIT
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** No universal harness guarantee; audit automatic merges and permissions before execution\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, dev\-community
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/AgentlyLabs/OpenFactory>) · [Source 2](<https://github.com/AgentlyLabs/OpenFactory/blob/HEAD/README.md>) · [Source 3](<https://github.com/AgentlyLabs/OpenFactory/blob/HEAD/LICENSE>) · [Source 4](<https://dev.to/hiroki-ii-ai/ai-daily-digest-december-28-2026-the-full-bsd-proof-drops-deepmind-locks-gemini-away-from-crypto-33bo>)

**Documented capabilities (missing = unknown):**

- Codex workflow: **yes** · Signed\-in Codex integration documented (2026-12-30) · [Evidence 1](<https://github.com/AgentlyLabs/OpenFactory/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://dev.to/hiroki-ii-ai/ai-daily-digest-december-28-2026-the-full-bsd-proof-drops-deepmind-locks-gemini-away-from-crypto-33bo>)

### [Pi](<https://github.com/earendil-works/pi>)

**What it is:** repo · local · Explore a minimal extensible coding\-agent CLI and reusable model/provider abstractions\.

- **Setup:** Node CLI, provider credentials and inspectable extensions; choose one harness for new work\.
- **Access and cost:** Free tool source; model access costs based on configured provider\.
- **License:** MIT
- **Suggested model effort:** High
- **Limits / check first:** Do not add broad or untrusted extensions; run with appropriate permissions\. Default\-branch commit dated 2026\-12\-30\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/earendil-works/pi>) · [Source 2](<https://github.com/earendil-works/pi/blob/HEAD/README.md>) · [Source 3](<https://github.com/earendil-works/pi/commit/6549fef836a13f6e9e8a073761c809616e5dd19a>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · README explicitly supports macOS; not a Codex plugin\. (2026-12-30) · [Evidence 1](<https://github.com/earendil-works/pi/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/jastfan/github-trending/blob/main/archives/2026-12/2026-12-25.md>)

### [Plannotator](<https://github.com/backnotprop/plannotator>)

**What it is:** repo · local · Review implementation plans, diffs and supporting documents in a visual local workspace\.

- **Setup:** Follow official installer or standalone TUI brew install plannotator/tap/plannotator\-tui; use documented Codex skill\.
- **Access and cost:** Apache source; model subscription and optional team sharing separate\.
- **License:** Apache\-2\.0
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** Review sensitive artifacts and get permission before sharing outside the workspace\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, dev\-community
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/backnotprop/plannotator>) · [Source 2](<https://github.com/backnotprop/plannotator/blob/HEAD/README.md>) · [Source 3](<https://github.com/backnotprop/plannotator/blob/HEAD/LICENSE-APACHE>) · [Source 4](<https://dev.to/noor4tech/plannotator-review-your-ai-coding-agents-plans-and-code-before-they-run-1g8d>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · macOS Homebrew instructions (2026-12-30) · [Evidence 1](<https://github.com/backnotprop/plannotator/blob/HEAD/README.md>)
- Browser-based: **yes** · Local browser plan review interface (2026-12-30) · [Evidence 1](<https://github.com/backnotprop/plannotator/blob/HEAD/README.md>)
- Codex workflow: **yes** · Codex integration documented (2026-12-30) · [Evidence 1](<https://github.com/backnotprop/plannotator/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://dev.to/noor4tech/plannotator-review-your-ai-coding-agents-plans-and-code-before-they-run-1g8d>)

### [Serena](<https://github.com/oraios/serena>)

**What it is:** repo · local · Give coding agents semantic code navigation/editing via language\-server\-backed tools\.

- **Setup:** Configure MCP server and appropriate language server\.
- **Access and cost:** Public repository; check model licenses, hosting/hardware and optional provider fees before use\.
- **License:** GPL\-3\.0\-or\-later; SolidLSP MIT
- **Suggested model effort:** High
- **Limits / check first:** README and unarchived public repository verified; no installation or independent runtime benchmark\. Community discussion is discovery evidence, not a product\-quality endorsement\.
- **Tags:** community\-discovery, reddit, public repository
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/oraios/serena>) · [Source 2](<https://github.com/oraios/serena/blob/main/README.md>) · [Source 3](<https://github.com/oraios/serena/blob/main/LICENSE>) · [Source 4](<https://www.reddit.com/r/codex/comments/1ulrwi7>)

**Documented capabilities (missing = unknown):**

- Codex workflow: **yes** · README lists Codex CLI and Codex App integration\. (2026-12-30) · [Evidence 1](<https://github.com/oraios/serena/blob/main/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://www.reddit.com/r/codex/comments/1ulrwi7>)

### [Skillshare](<https://github.com/runkids/skillshare>)

**What it is:** repo · local · Maintain shared approved skill files across coding tools and coordinate synchronization\.

- **Setup:** Local CLI with source/target configuration and preview workflow; inspect exact target files\.
- **Access and cost:** Free tool source; hosted sync infrastructure or agent use may cost independently\.
- **License:** MIT
- **Suggested model effort:** Medium
- **Limits / check first:** Syncing untrusted hooks or conflicting skills may alter behavior; ensure one trusted copy and avoid broad installs\. Default\-branch commit dated 2026\-12\-30\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/runkids/skillshare>) · [Source 2](<https://github.com/runkids/skillshare/blob/HEAD/README.md>) · [Source 3](<https://github.com/runkids/skillshare/commit/9d496622e6ba68a80703c451bad0ec97c1fc312a>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/jastfan/github-trending/blob/main/archives/2026-12/2026-12-29.md>)

### [Somnia](<https://github.com/cliping2077/somnia>)

**What it is:** repo · local · Store candidate rules from idle coding conversations with source quotes, project scope and reviewable journal\.

- **Setup:** Node/host adapter or MCP; inspect dry\-run and consent before wiring multi\-client hooks\.
- **Access and cost:** Local default with no model calls; optional consolidation choices can change cost\.
- **License:** MPL\-2\.0 core; MIT host adapters \(upstream README\)
- **Suggested model effort:** Medium
- **Limits / check first:** Small author\-run synthetic evaluation, not independent; explicit AGENTS\.md did better in the cited test; avoid saving private conversation material without need\. Default\-branch commit dated 2026\-12\-07\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/cliping2077/somnia>) · [Source 2](<https://github.com/Cliping2077/somnia>) · [Source 3](<https://github.com/Cliping2077/somnia/blob/HEAD/README.md>) · [Source 4](<https://github.com/Cliping2077/somnia/commit/a1824f0293b17598c8885dcbeecb3d4d6cf744ad>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · README and creator discussion document local default, no network/model calls, and Codex support\. (2026-12-30) · [Evidence 1](<https://github.com/Cliping2077/somnia/blob/HEAD/README.md>)
- Offline use: **yes** · README and creator discussion document local default, no network/model calls, and Codex support\. (2026-12-30) · [Evidence 1](<https://github.com/Cliping2077/somnia/blob/HEAD/README.md>)
- Codex workflow: **yes** · README and creator discussion document local default, no network/model calls, and Codex support\. (2026-12-30) · [Evidence 1](<https://github.com/Cliping2077/somnia/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/google-gemini/gemini-cli/discussions/30666>)

### [Supabase Agent Skills](<https://github.com/supabase/agent-skills>)

**What it is:** repo · both · Provider\-guidance skills for developing with Supabase services and data patterns\.

- **Setup:** Review skill prerequisites and choose only relevant documented setup guidance\.
- **Access and cost:** Managed DB/compute/storage quotas and pricing separate\.
- **License:** MIT License
- **Suggested model effort:** Medium for integration; High for auth/row\-level security design; deterministic tests\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Coding agents and skills
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/supabase/agent-skills>)

### [Superpowers](<https://github.com/obra/superpowers>)

**What it is:** repo · local · Composable engineering workflow skills for planning, tests and code review; adopt individual practices when genuinely useful\.

- **Setup:** Review single skill first; supported agent setup varies\. Official README describes optional visual\-companion version telemetry; disable if undesired\.
- **Access and cost:** Plugin code license separate from agent/model usage\.
- **License:** MIT License
- **Suggested model effort:** Do not assume a process pack makes every model better; compare a small reproducible task first\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Coding agents and skills
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/obra/superpowers>)

### [t3code](<https://github.com/pingdotgg/t3code>)

**What it is:** repo · unknown · Control supported coding agents across devices\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Public repository metadata verified December 30, 2026
- **License:** MIT
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Use trusted local or remote access configuration; not a game engine\.
- **Tags:** general, Agent workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/pingdotgg/t3code>) · [Source 2](<https://x.com/0xmovez/status/2134006314221416458>)

### [TaskCarry](<https://github.com/bryan123466/taskcarry>)

**What it is:** repo · local · Record versioned local tasks and file handoffs for agents across sessions\.

- **Setup:** Configure Python/SQLite MCP service as documented\.
- **Access and cost:** Public repository; check model licenses, hosting/hardware and optional provider fees before use\.
- **License:** MIT
- **Suggested model effort:** High
- **Limits / check first:** README and unarchived public repository verified; no installation or independent runtime benchmark\. Community discussion is discovery evidence, not a product\-quality endorsement\.
- **Tags:** community\-discovery, reddit, public repository
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/bryan123466/taskcarry>) · [Source 2](<https://github.com/bryan123466/taskcarry/blob/main/README.md>) · [Source 3](<https://github.com/bryan123466/taskcarry/blob/main/LICENSE>) · [Source 4](<https://www.reddit.com/r/LocalLLaMA/comments/1ygs31b>)

**Documented capabilities (missing = unknown):**

- Browser-based: **yes** · README documents local project board in browser\. (2026-12-30) · [Evidence 1](<https://github.com/bryan123466/taskcarry/blob/main/README.md>)
- Codex workflow: **yes** · README explicitly lists Codex MCP integration\. (2026-12-30) · [Evidence 1](<https://github.com/bryan123466/taskcarry/blob/main/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://www.reddit.com/r/LocalLLaMA/comments/1ygs31b>)

### [threejs\-game\-skills](<https://github.com/majidmanzarpour/threejs-game-skills>)

**What it is:** repo · unknown · Guide development of interactive Three\.js scenes, game UI, and playtest checks\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Public repository metadata verified December 30, 2026
- **License:** MIT
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Keep guidance relevant to the selected engine and scope\.
- **Tags:** general, Game engines and agent workflows
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/majidmanzarpour/threejs-game-skills>) · [Source 2](<https://x.com/0xpromptz/status/2133940464193507428>)

### [TokenEconomizer](<https://github.com/microsoft/tokeneconomizer>)

**What it is:** repo · local · Apply black\-box command hints to reduce repeated failed tool calls and inspect cost behavior in controlled coding sessions\.

- **Setup:** Documented local plugin/CLI; add only after a reproducible baseline\. It does not need provider keys of its own\.
- **Access and cost:** Free source; underlying coding\-agent use unchanged\.
- **License:** MIT
- **Suggested model effort:** Medium
- **Limits / check first:** Publisher's study does not establish universal token savings; context packaging may change by agent version\. Default\-branch commit dated 2026\-12\-18\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/microsoft/tokeneconomizer>) · [Source 2](<https://github.com/microsoft/TokenEconomizer>) · [Source 3](<https://github.com/microsoft/TokenEconomizer/blob/HEAD/README.md>) · [Source 4](<https://github.com/microsoft/TokenEconomizer/commit/7cdeb264383e9600445b1d86a6d5a4304a540ead>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · README explicitly names Codex and macOS, says plugin itself does not use API keys; ordinary agent costs remain\. (2026-12-30) · [Evidence 1](<https://github.com/microsoft/TokenEconomizer/blob/HEAD/README.md>)
- Mac compatibility: **yes** · README explicitly names Codex and macOS, says plugin itself does not use API keys; ordinary agent costs remain\. (2026-12-30) · [Evidence 1](<https://github.com/microsoft/TokenEconomizer/blob/HEAD/README.md>)
- Codex workflow: **yes** · README explicitly names Codex and macOS, says plugin itself does not use API keys; ordinary agent costs remain\. (2026-12-30) · [Evidence 1](<https://github.com/microsoft/TokenEconomizer/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/jastfan/github-trending/blob/main/archives/2026-12/2026-12-13.md>)

### [Transcript Coverage Audit](<https://github.com/itsdways/transcript-coverage-audit>)

**What it is:** repo · local · Compare expected tool\-result aliases to an exported transcript manifest and detect missing/orphaned entries\.

- **Setup:** Python standard library; prepare normalized manifests locally\.
- **Access and cost:** Free local MIT source\.
- **License:** MIT
- **Suggested model effort:** Suggested: Medium for manifest audit\.
- **Limits / check first:** Not a native chat parser or deleted\-result recovery tool\.
- **Tags:** community, local, verified source
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/itsdways/transcript-coverage-audit>)

### [World Taste](<https://github.com/starknightt/world-taste>)

**What it is:** repo · unknown · Supports browser\-world art direction with reference captures and repeatable visual\-review checks\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Public source; examples and tests
- **License:** MIT
- **Suggested model effort:** Medium \(suggested reasoning effort; not benchmarked\)
- **Limits / check first:** Use as a narrow art\-direction aid and validate on real gameplay viewpoints, not only a hero shot\. Build a consistent visual vocabulary for a small area\.
- **Tags:** general, Agent workflows and visual quality, World and terrain authoring, Mapping &amp; spatial
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/StarKnightt/world-taste>) · [Source 2](<https://x.com/anstapnever/status/2132463829544222974>) · [Source 3](<https://x.com/everyonebpup/status/2137120456121409974>)

## Data, science &amp; visualization

### [3d\-force\-graph](<https://github.com/vasturiano/3d-force-graph>)

**What it is:** repo · local · Render graphs and networks as interactive 3D scenes\.

- **Setup:** Install npm package and supply graph nodes/edges\.
- **Access and cost:** Local/browser; no service required
- **License:** MIT
- **Suggested model effort:** Medium for routine setup; High for difficult integration or review\. Recommendation, not a benchmark\.
- **Limits / check first:** Large force layouts can obscure patterns or cause slowdowns\.
- **Tags:** data visualization, local, Data visualization
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/vasturiano/3d-force-graph>) · [Source 2](<https://github.com/vasturiano/3d-force-graph/blob/master/README.md>) · [Source 3](<https://github.com/vasturiano/3d-force-graph/blob/master/LICENSE>)

### [Argilla](<https://github.com/argilla-io/argilla>)

**What it is:** repo · both · Human review and annotation of model outputs, feedback datasets and label curation workflows\.

- **Setup:** Deploy local server or compatible hosted instance; define schema and review guidelines\.
- **Access and cost:** Free source; managed hosting/model APIs may cost\.
- **License:** Apache\-2\.0\.
- **Suggested model effort:** Medium
- **Limits / check first:** Annotation quality depends on reviewers; avoid uploading private medical/study/personal data without authorization\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/argilla-io/argilla>) · [Source 2](<https://github.com/argilla-io/argilla/blob/HEAD/README.md>) · [Source 3](<https://github.com/argilla-io/argilla/blob/HEAD/LICENSE>) · [Source 4](<https://huggingface.co/docs/hub/main/en/datasets-argilla>) · [Source 5](<https://huggingface.co/blog/argilla-chatbot>)

### [arxiv\-mcp\-server](<https://github.com/blazickjp/arxiv-mcp-server>)

**What it is:** repo · local · Allow an MCP\-compatible agent to find and read arXiv papers\.

- **Setup:** Configure local MCP server using documented package\.
- **Access and cost:** Local tool; arXiv network access
- **License:** Apache\-2\.0
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Preprints are not peer\-reviewed by default\.
- **Tags:** science &amp; education, local, Science &amp; education
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/blazickjp/arxiv-mcp-server>) · [Source 2](<https://github.com/blazickjp/arxiv-mcp-server/blob/main/README.md>) · [Source 3](<https://github.com/blazickjp/arxiv-mcp-server/blob/main/LICENSE>)

### [Biopython](<https://github.com/biopython/biopython>)

**What it is:** repo · local · Bioinformatics sequence and file\-format processing with Python\.

- **Setup:** Install package; use local authorized datasets and verify formats\.
- **Access and cost:** Data/service and compute costs or license terms can differ\.
- **License:** Biopython License Agreement; some source files explicitly dual licensed with BSD 3\-Clause\. Check individual notices\.
- **Suggested model effort:** Medium for pipeline design; no model tokens for deterministic sequence processing\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Data and science
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/biopython/biopython>) · [Source 2](<https://github.com/biopython/biopython/blob/master/LICENSE.rst>)

### [Copernicus Browser](<https://browser.dataspace.copernicus.eu>)

**What it is:** site · unknown · Explore satellite and geographic imagery for terrain workflows\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Primary Copernicus portal loads; documentation available
- **License:** Not an open\-source repository; see linked creator/product terms
- **Suggested model effort:** Medium \(suggested reasoning effort; not benchmarked\)
- **Limits / check first:** Check individual dataset resolution, terms and permitted redistribution\. Later terrain and vegetation context, not camera\-height textures\.
- **Tags:** general, Terrain and geospatial data, World and terrain authoring, Mapping &amp; spatial
- **Primary-source evidence (2026-12-30):** [Source 1](<https://browser.dataspace.copernicus.eu>)

### [d3](<https://github.com/d3/d3>)

**What it is:** repo · local · Make custom interactive data\-driven graphics in the browser\.

- **Setup:** Install npm package or import modules\.
- **Access and cost:** Local/browser; no service required
- **License:** ISC
- **Suggested model effort:** Medium for routine setup; High for difficult integration or review\. Recommendation, not a benchmark\.
- **Limits / check first:** Developer must choose correct data encodings\.
- **Tags:** data visualization, local, Data visualization
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/d3/d3>) · [Source 2](<https://github.com/d3/d3/blob/main/README.md>) · [Source 3](<https://github.com/d3/d3/blob/main/LICENSE>)

### [Datasets](<https://github.com/huggingface/datasets>)

**What it is:** repo · local · Efficient dataset loading, streaming and transformations, useful for reproducibly comparing training data and evaluating study or creative pipelines\.

- **Setup:** Python library, documented local files or Hub datasets; choose small sample and pin revision\.
- **Access and cost:** Free library; datasets storage and cloud computation may cost\.
- **License:** Apache\-2\.0 code; datasets have independent licenses\.
- **Suggested model effort:** Medium
- **Limits / check first:** Preserve dataset provenance; streaming requires access to network source unless already local; inspect personal data rights\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/huggingface/datasets>) · [Source 2](<https://github.com/huggingface/datasets/blob/HEAD/README.md>) · [Source 3](<https://github.com/huggingface/datasets/blob/HEAD/LICENSE>) · [Source 4](<https://huggingface.co/docs/datasets/index>)

### [DataTrove](<https://github.com/huggingface/datatrove>)

**What it is:** repo · local · Large\-scale dataset filtering, processing and deduplication using configurable pipeline blocks\.

- **Setup:** Python package; local subset before distributed data jobs, choose parsers/filters and track provenance\.
- **Access and cost:** Free source; storage/CPU/distributed processing may be expensive\.
- **License:** Apache\-2\.0\.
- **Suggested model effort:** High
- **Limits / check first:** Filtering/heuristics can remove useful language data; dataset licenses and privacy must be preserved\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/huggingface/datatrove>) · [Source 2](<https://github.com/huggingface/datatrove/blob/HEAD/README.md>) · [Source 3](<https://github.com/huggingface/datatrove/blob/HEAD/LICENSE>) · [Source 4](<https://huggingface.co/datasets/HuggingFaceFW/fineweb>)

### [Distilabel](<https://github.com/argilla-io/distilabel>)

**What it is:** repo · both · Generate and curate synthetic instruction/preference datasets using repeatable pipelines and model feedback\.

- **Setup:** Python library, compatible model providers and a small test dataset; record inputs/scoring\.
- **Access and cost:** Free code; inference calls or cloud models may cost\.
- **License:** Apache\-2\.0\.
- **Suggested model effort:** High
- **Limits / check first:** Synthetic data can amplify bias, errors and contamination; independent human evaluation needed\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/argilla-io/distilabel>) · [Source 2](<https://github.com/argilla-io/distilabel/blob/HEAD/README.md>) · [Source 3](<https://github.com/argilla-io/distilabel/blob/HEAD/LICENSE>) · [Source 4](<https://huggingface.co/docs/hub/main/datasets-distilabel>) · [Source 5](<https://huggingface.co/blog/dvilasuero/synthetic-data-with-llama3-distilabel>)

### [DuckDB](<https://github.com/duckdb/duckdb>)

**What it is:** repo · local · Embedded SQL analytics over local files such as CSV or Parquet without setting up a full database service\.

- **Setup:** Install CLI or Python/other language binding\.
- **Access and cost:** No model/API cost required for batch queries\.
- **License:** MIT License
- **Suggested model effort:** No reasoning for SQL execution; Medium for query design, verify aggregates\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Data and science
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/duckdb/duckdb>)

### [echarts](<https://github.com/apache/echarts>)

**What it is:** repo · local · Build configurable interactive charts for data dashboards\.

- **Setup:** Install npm package\.
- **Access and cost:** Local/browser; no service required
- **License:** Apache\-2\.0
- **Suggested model effort:** Medium for routine setup; High for difficult integration or review\. Recommendation, not a benchmark\.
- **Limits / check first:** Charts do not validate underlying data\.
- **Tags:** data visualization, local, Data visualization
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/apache/echarts>) · [Source 2](<https://github.com/apache/echarts/blob/master/README.md>) · [Source 3](<https://github.com/apache/echarts/blob/master/LICENSE>)

### [genesis\-world](<https://github.com/genesis-embodied-ai/genesis-world>)

**What it is:** repo · local · Build physics simulation environments for robotics and embodied AI\.

- **Setup:** Use supported Python environment and check GPU/backend\.
- **Access and cost:** Local code; hardware and dependencies vary
- **License:** Apache\-2\.0
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Do not assume sim\-to\-real transfer\.
- **Tags:** simulation &amp; scientific computing, local, Simulation &amp; scientific computing
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/Genesis-Embodied-AI/genesis-world>) · [Source 2](<https://github.com/Genesis-Embodied-AI/genesis-world/blob/main/README.md>) · [Source 3](<https://github.com/Genesis-Embodied-AI/genesis-world/blob/main/LICENSE>)

### [GPX Ascent Audit](<https://github.com/itsdways/gpx-ascent-audit>)

**What it is:** repo · local · Compare ascent calculations and identify elevation gaps/segments in GPX data\.

- **Setup:** Python; run local CLI on a GPX file\.
- **Access and cost:** Free local MIT source\.
- **License:** MIT
- **Suggested model effort:** Suggested: Medium; High for interpretation of measurement artifacts\.
- **Limits / check first:** Not ground truth elevation or route safety advice\.
- **Tags:** community, local, verified source, Data &amp; research
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/itsdways/gpx-ascent-audit>)

### [jupyter\-mcp\-server](<https://github.com/datalayer/jupyter-mcp-server>)

**What it is:** repo · both · Connect an AI agent to Jupyter notebook workflows via MCP\.

- **Setup:** Configure Jupyter/MCP connection; inspect permissions\.
- **Access and cost:** Local or hosted notebook; compute may cost
- **License:** BSD\-3\-Clause
- **Suggested model effort:** Medium for routine setup; High for difficult integration or review\. Recommendation, not a benchmark\.
- **Limits / check first:** Executing notebook cells can run arbitrary code\.
- **Tags:** data &amp; integrations, local, hosted, Data &amp; integrations
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/datalayer/jupyter-mcp-server>) · [Source 2](<https://github.com/datalayer/jupyter-mcp-server/blob/main/README.md>) · [Source 3](<https://github.com/datalayer/jupyter-mcp-server/blob/main/LICENSE>)

### [JupyterLab](<https://github.com/jupyterlab/jupyterlab>)

**What it is:** repo · both · Reproducible notebooks that combine executable analyses, explanatory text and plots\.

- **Setup:** Install Python package; launch locally with controlled data access\.
- **Access and cost:** Compute/hosting costs separate; no model built in required\.
- **License:** BSD 3\-Clause
- **Suggested model effort:** Medium to design an analysis, rerun without model tokens\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Data and science
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/jupyterlab/jupyterlab>)

### [LeRobot](<https://github.com/huggingface/lerobot>)

**What it is:** repo · local · Learn and evaluate benign robot imitation/motion policies and simulation datasets with reusable data tooling\.

- **Setup:** Python/PyTorch environment, documented simulator or supported robotics hardware; controlled safe simulation first\.
- **Access and cost:** Free library; physical robots, GPUs and datasets access may incur costs\.
- **License:** Apache\-2\.0\.
- **Suggested model effort:** High
- **Limits / check first:** Physical robot hardware is not necessary for simulations; policy safety and model/data licenses require assessment\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/huggingface/lerobot>) · [Source 2](<https://github.com/huggingface/lerobot/blob/HEAD/README.md>) · [Source 3](<https://github.com/huggingface/lerobot/blob/HEAD/LICENSE>) · [Source 4](<https://huggingface.co/docs/lerobot/index>)

### [marimo](<https://github.com/marimo-team/marimo>)

**What it is:** repo · local · Reactive Python notebooks for reproducible analyses and interactive scripts, with execution dependencies visible\.

- **Setup:** Install Python package and run/edit an authorized notebook\.
- **Access and cost:** Compute and optional hosted prices separate\.
- **License:** Apache License 2\.0
- **Suggested model effort:** Use reactive deterministic analysis, review generated formulas, do not duplicate existing useful Jupyter workflows\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Data and science
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/marimo-team/marimo>)

### [mcp\-clickhouse](<https://github.com/clickhouse/mcp-clickhouse>)

**What it is:** repo · unknown · Allow MCP\-enabled agents to inspect and query ClickHouse\.

- **Setup:** Configure credentials using least privilege and documented server\.
- **Access and cost:** Connector code; database hosting may cost
- **License:** Apache\-2\.0
- **Suggested model effort:** Medium for routine setup; High for difficult integration or review\. Recommendation, not a benchmark\.
- **Limits / check first:** Use read\-only accounts; prevent accidental disclosure\.
- **Tags:** data &amp; integrations, Data &amp; integrations
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/ClickHouse/mcp-clickhouse>) · [Source 2](<https://github.com/ClickHouse/mcp-clickhouse/blob/main/README.md>) · [Source 3](<https://github.com/ClickHouse/mcp-clickhouse/blob/main/LICENSE>)

### [mcp\-toolbox](<https://github.com/googleapis/mcp-toolbox>)

**What it is:** repo · unknown · Define database tools that AI agents can invoke via MCP\.

- **Setup:** Configure server and supported database credentials\.
- **Access and cost:** Server code; infrastructure charges separate
- **License:** Apache\-2\.0
- **Suggested model effort:** Medium for routine setup; High for difficult integration or review\. Recommendation, not a benchmark\.
- **Limits / check first:** Never grant broad write access for read\-only questions\.
- **Tags:** data &amp; integrations, Data &amp; integrations
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/googleapis/mcp-toolbox>) · [Source 2](<https://github.com/googleapis/mcp-toolbox/blob/main/README.md>) · [Source 3](<https://github.com/googleapis/mcp-toolbox/blob/main/LICENSE>)

### [MolecularNodes](<https://github.com/bradyajohnston/molecularnodes>)

**What it is:** repo · local · Visualize molecular structures in Blender for science communication\.

- **Setup:** Install Blender add\-on; follow molecular data setup\.
- **Access and cost:** Local; no service required
- **License:** GPL\-3\.0 \(see license for terms\)
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Scientific structures and visual representation need validation\.
- **Tags:** science &amp; education, local, Science &amp; education
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/BradyAJohnston/MolecularNodes>) · [Source 2](<https://github.com/BradyAJohnston/MolecularNodes/blob/main/README.md>) · [Source 3](<https://github.com/BradyAJohnston/MolecularNodes/blob/main/LICENSE>)

### [mujoco](<https://github.com/google-deepmind/mujoco>)

**What it is:** repo · local · Simulate articulated bodies and contacts for research and mechanical tests\.

- **Setup:** Install Python bindings or library\.
- **Access and cost:** Local; no service required
- **License:** Apache\-2\.0
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Simulation cannot by itself establish real\-world safety\.
- **Tags:** simulation &amp; scientific computing, local, Simulation &amp; scientific computing
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/google-deepmind/mujoco>) · [Source 2](<https://github.com/google-deepmind/mujoco/blob/main/README.md>) · [Source 3](<https://github.com/google-deepmind/mujoco/blob/main/LICENSE>)

### [neuroai](<https://github.com/facebookresearch/neuroai>)

**What it is:** repo · unknown · Explore project code and research methods for computational neuroscience and AI\.

- **Setup:** Follow project\-specific reproducibility instructions\.
- **Access and cost:** Research code; check data/access requirements
- **License:** MIT
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Read project paper and evaluation; not clinical advice\.
- **Tags:** science &amp; education, Science &amp; education
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/facebookresearch/neuroai>) · [Source 2](<https://github.com/facebookresearch/neuroai/blob/main/README.md>) · [Source 3](<https://github.com/facebookresearch/neuroai/blob/main/LICENSE>)

### [pandas](<https://github.com/pandas-dev/pandas>)

**What it is:** repo · local · Established Python dataframe and time\-series tools for transforming and auditing datasets\.

- **Setup:** Install supported package; test column types, missing values and joins\.
- **Access and cost:** No model needed for repeated analysis; data/compute costs separate\.
- **License:** BSD 3\-Clause "New" or "Revised" License
- **Suggested model effort:** Use familiar tooling for moderate datasets; prefer existing validated workflow over migrating for novelty\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Data and science
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/pandas-dev/pandas>)

### [Polars](<https://github.com/pola-rs/polars>)

**What it is:** repo · local · Fast dataframe transforms and analytics on local tabular data\.

- **Setup:** Install supported Python/Rust package; use lazy queries where useful\.
- **Access and cost:** Hardware/optional hosted offerings separate; pricing not verified\.
- **License:** MIT License
- **Suggested model effort:** Deterministic transforms; use reasoning only for defining methodology\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Data and science
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/pola-rs/polars>)

### [Poldrix](<https://github.com/poldrix-org/poldrix>)

**What it is:** repo · local · Self\-host a data pipeline, warehouse and reporting environment\.

- **Setup:** Use documented Docker Compose on a Linux server, at least 4 CPUs,16 GB RAM,60 GB disk\.
- **Access and cost:** AGPL\-3\.0 platform; server/storage/model usage and some component terms separate\.
- **License:** AGPL\-3\.0
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** Heavy stack; do not treat as a lightweight offline utility for a constrained laptop\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, hacker\-news
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/poldrix-org/poldrix>) · [Source 2](<https://github.com/poldrix-org/poldrix/blob/HEAD/README.md>) · [Source 3](<https://github.com/poldrix-org/poldrix/blob/HEAD/LICENSE>) · [Source 4](<https://news.ycombinator.com/item?id=51085264>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://news.ycombinator.com/item?id=51085264>)

### [scientific\-agent\-skills](<https://github.com/k-dense-ai/scientific-agent-skills>)

**What it is:** repo · local · Find specialized reusable agent workflows for scientific computing and research\.

- **Setup:** Select relevant skills and inspect instructions before installation\.
- **Access and cost:** Local skill files; underlying services may incur costs
- **License:** MIT License
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Third\-party skills can execute code; check methods and primary literature\.
- **Tags:** science &amp; education, local, Science &amp; education, general, Data and science
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/K-Dense-AI/scientific-agent-skills>) · [Source 2](<https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/README.md>) · [Source 3](<https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/LICENSE.md>)

### [SciPy](<https://github.com/scipy/scipy>)

**What it is:** repo · local · Scientific computing for optimization, statistics, signal processing and numerical methods\.

- **Setup:** Install supported Python package and validate numerical assumptions\.
- **Access and cost:** No model/API cost required\.
- **License:** BSD 3\-Clause "New" or "Revised" License
- **Suggested model effort:** Deterministic numerical calculations; use High only for complex inference design\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Data and science
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/scipy/scipy>)

### [SPlisHSPlasH](<https://github.com/interactivecomputergraphics/splishsplash>)

**What it is:** repo · local · Investigate particle\-based fluid simulation for physics and graphics\.

- **Setup:** Build or use documented release\.
- **Access and cost:** Local; no service required
- **License:** MIT
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Not a drop\-in browser game water shader\.
- **Tags:** simulation &amp; scientific computing, local, Simulation &amp; scientific computing
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/InteractiveComputerGraphics/SPlisHSPlasH>) · [Source 2](<https://github.com/InteractiveComputerGraphics/SPlisHSPlasH/blob/master/README.md>) · [Source 3](<https://github.com/InteractiveComputerGraphics/SPlisHSPlasH/blob/master/LICENSE>)

### [Streamlit](<https://github.com/streamlit/streamlit>)

**What it is:** repo · both · Quick Python data dashboards and interactive analysis interfaces\.

- **Setup:** Install Python package, write app, and run official CLI\.
- **Access and cost:** Deployment and optional cloud costs separate; pricing not verified\.
- **License:** Apache License 2\.0
- **Suggested model effort:** Medium for a dashboard, no reasoning for regular refreshes\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Data and science
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/streamlit/streamlit>)

### [SymPy](<https://github.com/sympy/sympy>)

**What it is:** repo · local · Symbolic math, algebra, calculus and exact expression checks\.

- **Setup:** Install package; construct symbolic expressions and inspect assumptions\.
- **Access and cost:** No model/API needed\.
- **License:** New BSD License \(unless otherwise specified by individual files\)\.
- **Suggested model effort:** Use exact symbolic computation to verify math rather than relying on generated reasoning alone\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Data and science
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/sympy/sympy>) · [Source 2](<https://github.com/sympy/sympy/blob/master/LICENSE>)

### [taichi](<https://github.com/taichi-dev/taichi>)

**What it is:** repo · local · Write accelerated numerical simulation/graphics kernels in Python\.

- **Setup:** Install package and choose backend\.
- **Access and cost:** Local; hardware\-dependent
- **License:** Apache\-2\.0
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Check platform support and numerical behavior\.
- **Tags:** simulation &amp; scientific computing, local, Simulation &amp; scientific computing
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/taichi-dev/taichi>) · [Source 2](<https://github.com/taichi-dev/taichi/blob/master/README.md>) · [Source 3](<https://github.com/taichi-dev/taichi/blob/master/LICENSE>)

### [vega\-lite](<https://github.com/vega/vega-lite>)

**What it is:** repo · local · Define statistical graphics declaratively in JSON\.

- **Setup:** Use JS package, editor or visualization integration\.
- **Access and cost:** Local/browser; no service required
- **License:** BSD\-3\-Clause
- **Suggested model effort:** Medium for routine setup; High for difficult integration or review\. Recommendation, not a benchmark\.
- **Limits / check first:** Complex charts still require data literacy\.
- **Tags:** data visualization, local, Data visualization, general, Data and visualization
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/vega/vega-lite>) · [Source 2](<https://github.com/vega/vega-lite/blob/main/README.md>) · [Source 3](<https://github.com/vega/vega-lite/blob/main/LICENSE>)

### [xyflow](<https://github.com/xyflow/xyflow>)

**What it is:** repo · local · Create interactive node diagrams and visual workflows\.

- **Setup:** Select React Flow or Svelte Flow package\.
- **Access and cost:** Local/browser; optional commercial products separate
- **License:** MIT
- **Suggested model effort:** Medium for routine setup; High for difficult integration or review\. Recommendation, not a benchmark\.
- **Limits / check first:** Node UI is not an execution or scheduling engine\.
- **Tags:** data visualization, local, Data visualization
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/xyflow/xyflow>) · [Source 2](<https://github.com/xyflow/xyflow/blob/main/README.md>) · [Source 3](<https://github.com/xyflow/xyflow/blob/main/LICENSE>)

## Deployment &amp; operations

### [Better Auth](<https://github.com/better-auth/better-auth>)

**What it is:** repo · both · Implement application authentication with conventional TypeScript APIs and vetted integration patterns\.

- **Setup:** Install package in compatible app, choose supported storage/adapter; configure secure OAuth/session flow\.
- **Access and cost:** Free source; identity providers, hosting and paid extensions may incur cost\.
- **License:** MIT
- **Suggested model effort:** High
- **Limits / check first:** Authentication changes require security review; use official configuration and protect secrets, sessions and consent\. Default\-branch commit dated 2026\-12\-29\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/better-auth/better-auth>) · [Source 2](<https://github.com/better-auth/better-auth/blob/HEAD/README.md>) · [Source 3](<https://github.com/better-auth/better-auth/commit/498825473a8b1482ed39ac1a1e897db96a9214c3>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/jastfan/github-trending/blob/main/archives/2026-12/2026-12-24.md>)

### [Coolify](<https://github.com/coollabsio/coolify>)

**What it is:** repo · both · Self\-hosted app deployment and service management; alternative when managed hosting limits are problematic\.

- **Setup:** Deploy on supported server and configure DNS/TLS/security\.
- **Access and cost:** Server/container resources and optional hosted service separate; pricing not verified\.
- **License:** Apache License 2\.0
- **Suggested model effort:** Medium for deploy plan; High for production security and migration\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Deployment
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/coollabsio/coolify>)

### [CubeSandbox](<https://github.com/tencentcloud/cubesandbox>)

**What it is:** repo · local · Evaluate isolated execution environments for agent\-created jobs and disposable testing workspaces\.

- **Setup:** Self\-host runtime with required virtualization/container infrastructure; follow supported platform docs\.
- **Access and cost:** Public source; compute instances, image downloads and hosting may cost\.
- **License:** Apache\-2\.0 \(upstream README\)
- **Suggested model effort:** High
- **Limits / check first:** Isolation depends on deployed kernel/runtime configuration; do not assume a universal sandbox or Mac compatibility\. Default\-branch commit dated 2026\-12\-30\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/tencentcloud/cubesandbox>) · [Source 2](<https://github.com/TencentCloud/CubeSandbox>) · [Source 3](<https://github.com/TencentCloud/CubeSandbox/blob/HEAD/README.md>) · [Source 4](<https://github.com/TencentCloud/CubeSandbox/commit/c1bbe829df48c85ddfe7af35435d2ba261289dfe>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/jastfan/github-trending/blob/main/archives/2026-12/2026-12-29.md>)

### [Docker Compose](<https://github.com/docker/compose>)

**What it is:** repo · local · Declare multi\-service development environments and reproducible integration stacks\.

- **Setup:** Use supported Compose plugin with a compatible engine\.
- **Access and cost:** Compose code license is separate from Docker Desktop subscription terms and hosting\.
- **License:** Apache License 2\.0
- **Suggested model effort:** No tokens for repeat builds; Medium for first reproducible config\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Deployment
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/docker/compose>)

### [Infisical](<https://github.com/infisical/infisical>)

**What it is:** repo · both · Centralize secrets and scoped agent/service access rather than hard\-coding keys in repositories\.

- **Setup:** Self\-host or managed service with configured auth, access policies and compatible integration\.
- **Access and cost:** MIT core; vendor commercial enterprise and cloud offerings have separate terms\.
- **License:** MIT core; enterprise directories separately licensed \(upstream README\)
- **Suggested model effort:** High
- **Limits / check first:** A secret manager needs carefully defined permissions, key rotation and backup; never grant broad access by default\. Default\-branch commit dated 2026\-12\-29\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/infisical/infisical>) · [Source 2](<https://github.com/Infisical/infisical>) · [Source 3](<https://github.com/Infisical/infisical/blob/HEAD/README.md>) · [Source 4](<https://github.com/Infisical/infisical/commit/93de1f840cbd306afc026de09db9bfd52eb5eecb>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/kouweizhu/agents-radar/issues/1252>)

### [Lightkeeper](<https://github.com/kalaksi/lightkeeper>)

**What it is:** repo · local · Inspect Linux hosts over SSH and expose reviewed host operations to agents if desired\.

- **Setup:** Official Flatpak Linux client; configure SSH, and separately review optional service/MCP setup\.
- **Access and cost:** AGPL\-3\.0 source, alternative licenses and component terms documented; server costs separate\.
- **License:** AGPL\-3\.0
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** Remote operations need narrow credential scopes and approval; optional daemon changes host state\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, hacker\-news
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/kalaksi/lightkeeper>) · [Source 2](<https://github.com/kalaksi/lightkeeper/blob/HEAD/README.md>) · [Source 3](<https://github.com/kalaksi/lightkeeper/blob/HEAD/LICENSE>) · [Source 4](<https://news.ycombinator.com/item?id=51048980>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://news.ycombinator.com/item?id=51048980>)

### [OpenSpans](<https://github.com/openspans/openspans>)

**What it is:** repo · both · Route, sample and redact OpenTelemetry traces before handing them to a chosen destination\.

- **Setup:** Docker Compose or npx openspans; configure destination credentials and redaction rules\.
- **Access and cost:** Apache source; storage, hosted observability and vendor usage may cost\.
- **License:** Apache\-2\.0
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** Test redaction with synthetic secrets; routing is not a guarantee that all private data is removed\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, hacker\-news
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/openspans/openspans>) · [Source 2](<https://github.com/openspans/openspans/blob/HEAD/README.md>) · [Source 3](<https://github.com/openspans/openspans/blob/HEAD/LICENSE>) · [Source 4](<https://news.ycombinator.com/item?id=50936318>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · macOS installation documented (2026-12-30) · [Evidence 1](<https://github.com/openspans/openspans/blob/HEAD/README.md>)
- Codex workflow: **yes** · Codex CLI integration documented (2026-12-30) · [Evidence 1](<https://github.com/openspans/openspans/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://news.ycombinator.com/item?id=50936318>)

### [Podman](<https://github.com/podman-container-tools/podman>)

**What it is:** repo · both · OCI container engine suitable for reproducible isolated development and deployment\.

- **Setup:** Install supported package; macOS typically uses a Linux VM backend\.
- **Access and cost:** Local compute/storage or cloud host costs separate\.
- **License:** Apache License 2\.0
- **Suggested model effort:** No model for routine containers; avoid duplicate large images/toolchains\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Deployment
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/podman-container-tools/podman>)

### [Sentry Toolkit](<https://github.com/getsentry/toolkit>)

**What it is:** repo · unknown · Inspect error telemetry and issues from agent workflows\.

- **Setup:** Configure supported Sentry MCP integration\.
- **Access and cost:** Connector code; Sentry account/hosting may be required
- **License:** FSL\-1\.1\-Apache\-2\.0 \(source\-available, competing\-use restrictions\)
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Telemetry can contain sensitive user data\. Source\-available competing\-use restrictions apply; review terms before redistribution\.
- **Tags:** deployment &amp; operations
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/getsentry/toolkit>) · [Source 2](<https://github.com/getsentry/toolkit/blob/main/README.md>) · [Source 3](<https://github.com/getsentry/toolkit/blob/main/LICENSE.md>)

### [Tauri](<https://github.com/tauri-apps/tauri>)

**What it is:** repo · local · Build native desktop/mobile app shells with a web front end and Rust backend\.

- **Setup:** Install official toolchain for the actual target platform; test packaging and distribution separately\.
- **Access and cost:** Code license separate from signing, app\-store and distribution fees; infrastructure costs vary\.
- **License:** MIT or Apache\-2\.0 where applicable; verify component and dependency terms\.
- **Suggested model effort:** High for cross\-platform packaging/security architecture only when browser version is already stable\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Deployment
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/tauri-apps/tauri>) · [Source 2](<https://github.com/tauri-apps/tauri/blob/dev/README.md#licenses>)

### [terraform\-mcp\-server](<https://github.com/hashicorp/terraform-mcp-server>)

**What it is:** repo · unknown · Give MCP\-capable agents access to Terraform ecosystem context\.

- **Setup:** Follow HashiCorp server configuration\.
- **Access and cost:** Public tool; provider/cloud costs separate
- **License:** MPL\-2\.0
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Review plans and credentials before infrastructure changes\.
- **Tags:** deployment &amp; operations
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/hashicorp/terraform-mcp-server>) · [Source 2](<https://github.com/hashicorp/terraform-mcp-server/blob/main/README.md>) · [Source 3](<https://github.com/hashicorp/terraform-mcp-server/blob/main/LICENSE>)

## Developer environments

### [CC Switch](<https://github.com/farion1231/cc-switch>)

**What it is:** repo · local · Inspect and manage selected coding\-client configuration or provider profiles from a desktop interface\.

- **Setup:** Use authoritative desktop release; back up configuration and review changes manually\.
- **Access and cost:** Public source; chosen services may require paid account/API usage\.
- **License:** MIT
- **Suggested model effort:** Medium
- **Limits / check first:** Handles credentials and client configuration; do not bypass provider restrictions or auto\-rewrite sensitive settings\. Default\-branch commit dated 2026\-12\-30\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/farion1231/cc-switch>) · [Source 2](<https://github.com/farion1231/cc-switch/blob/HEAD/README.md>) · [Source 3](<https://github.com/farion1231/cc-switch/commit/26d6ac196b409287f0d5f15e9845e997b99ffd8c>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · README explicitly documents macOS and Codex client support\. (2026-12-30) · [Evidence 1](<https://github.com/farion1231/cc-switch/blob/HEAD/README.md>)
- Codex workflow: **yes** · README explicitly documents macOS and Codex client support\. (2026-12-30) · [Evidence 1](<https://github.com/farion1231/cc-switch/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/jastfan/github-trending/blob/main/archives/2026-12/2026-12-25.md>)

### [code\-server](<https://github.com/coder/code-server>)

**What it is:** repo · both · VS Code\-style editing in a browser on a machine you control\.

- **Setup:** Install official package and deploy on a trusted server; configure TLS/auth\.
- **Access and cost:** Server and storage costs separate; not an AI model itself\.
- **License:** MIT License
- **Suggested model effort:** No model tokens; use normal editor for manual tasks\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Local and cloud IDE
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/coder/code-server>)

### [Coder](<https://github.com/coder/coder>)

**What it is:** repo · both · Repeatable remote workspaces backed by templates; team or multi\-machine coding environments\.

- **Setup:** Install Coder and provision infrastructure/workspace templates\.
- **Access and cost:** Infrastructure and optional commercial features separate; pricing not verified\.
- **License:** GNU Affero General Public License v3\.0
- **Suggested model effort:** High only to design the initial security/deployment setup; deterministic thereafter\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Local and cloud IDE
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/coder/coder>)

### [Gradio](<https://github.com/gradio-app/gradio>)

**What it is:** repo · both · Python interface framework to make shareable local ML/tool prototypes and preview workflows before production UI design\.

- **Setup:** Python package, wire functions and define input/output; host local or deploy to Spaces if desired\.
- **Access and cost:** Free local\. HF Spaces CPU Basic hardware has no hourly cost, but creating a Gradio or Docker compute Space requires a paid plan; optional inference and GPU upgrades separately billed\.
- **License:** Apache\-2\.0\.
- **Suggested model effort:** Medium
- **Limits / check first:** A demo UI is not a production auth/security boundary; hosting configuration and data upload need consideration\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/gradio-app/gradio>) · [Source 2](<https://github.com/gradio-app/gradio/blob/HEAD/README.md>) · [Source 3](<https://github.com/gradio-app/gradio/blob/HEAD/LICENSE>) · [Source 4](<https://huggingface.co/blog/gradio-spaces>) · [Source 5](<https://huggingface.co/docs/hub/spaces-sdks-gradio>) · [Source 6](<https://huggingface.co/docs/hub/spaces-overview>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · Apache\-licensed framework supports localhost development\. (2026-12-30) · [Evidence 1](<https://github.com/gradio-app/gradio/blob/HEAD/README.md>)
- Free hosted use: **no** · HF Spaces CPU Basic hardware has no hourly cost but creating compute\-backed Gradio or Docker Space now requires paid plan; static Spaces are different\. (2026-12-30) · [Evidence 1](<https://github.com/gradio-app/gradio/blob/HEAD/README.md>) · [Evidence 2](<https://huggingface.co/docs/hub/spaces-overview>)
- Codex workflow: **yes** · Official README describes Gradio skill installed into \.agents/skills for Codex\. (2026-12-30) · [Evidence 1](<https://github.com/gradio-app/gradio/blob/HEAD/README.md>)

### [Kiri](<https://github.com/erikhellman/kiri>)

**What it is:** repo · local · Open large text files and edit Markdown with previews in a native lightweight interface\.

- **Setup:** Official macOS 26 download and source repository\.
- **Access and cost:** Apache source; no paid\-service claim\.
- **License:** Apache\-2\.0
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** A text editor rather than a complete IDE or agent; macOS version requirement excludes older systems\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, hacker\-news
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/ErikHellman/kiri>) · [Source 2](<https://github.com/ErikHellman/kiri/blob/HEAD/README.md>) · [Source 3](<https://github.com/ErikHellman/kiri/blob/HEAD/LICENSE-APACHE>) · [Source 4](<https://news.ycombinator.com/item?id=51051509>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · macOS26 native (2026-12-30) · [Evidence 1](<https://github.com/ErikHellman/kiri/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://news.ycombinator.com/item?id=51051509>)

### [Meta CLI](<https://github.com/gitkb/meta>)

**What it is:** repo · local · Coordinate several Git repositories and worktrees with an explicit dependency/workspace map\.

- **Setup:** brew install gitkb/tap/meta\-cli; configure \.meta\.yaml and use dry\-run before cross\-repo execution\.
- **Access and cost:** MIT source; local tool\.
- **License:** MIT
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** Bulk commands can modify multiple projects; validate paths and permissions before writes\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, hacker\-news
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/gitkb/meta>) · [Source 2](<https://github.com/gitkb/meta/blob/HEAD/README.md>) · [Source 3](<https://github.com/gitkb/meta/blob/HEAD/LICENSE>) · [Source 4](<https://news.ycombinator.com/item?id=50746858>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · macOS Homebrew documented (2026-12-30) · [Evidence 1](<https://github.com/gitkb/meta/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://news.ycombinator.com/item?id=50746858>)

### [Offdesk](<https://github.com/zalify/offdesk>)

**What it is:** repo · both · Manage work across a user\-controlled multi\-machine coding setup using role and session views\.

- **Setup:** Self\-hosted hub/client with signed macOS app option and existing coding\-agent CLIs\.
- **Access and cost:** Public source; underlying provider quotas and network/compute infrastructure costs remain\.
- **License:** MIT
- **Suggested model effort:** High
- **Limits / check first:** Remote access and file/session sharing expand sensitive scope; isolate devices and keep approval gates intact\. Default\-branch commit dated 2026\-12\-30\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/zalify/offdesk>) · [Source 2](<https://github.com/zalify/offdesk/blob/HEAD/README.md>) · [Source 3](<https://github.com/zalify/offdesk/commit/75c23f1f6d49e12e5fb211492378ef7fdb82d4dd>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · README explicitly documents native macOS hub/client and Codex engine\. (2026-12-30) · [Evidence 1](<https://github.com/zalify/offdesk/blob/HEAD/README.md>)
- Codex workflow: **yes** · README explicitly documents native macOS hub/client and Codex engine\. (2026-12-30) · [Evidence 1](<https://github.com/zalify/offdesk/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/jastfan/github-trending/blob/main/archives/2026-12/2026-12-29.md>)

### [Onlook](<https://github.com/onlook-dev/onlook>)

**What it is:** repo · local · Edit a web project visually while using an existing coding\-agent subscription\.

- **Setup:** Follow official desktop install for macOS or Windows and connect the coding agent\.
- **Access and cost:** Free editor; AI provider subscription or usage separate\.
- **License:** Apache\-2\.0
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** Code stays local, but connected models receive requests; do not assume assets share the code license\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, hacker\-news
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/onlook-dev/onlook>) · [Source 2](<https://github.com/onlook-dev/onlook/blob/HEAD/README.md>) · [Source 3](<https://github.com/onlook-dev/onlook/blob/HEAD/LICENSE>) · [Source 4](<https://news.ycombinator.com/item?id=50562320>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · Free editor, excludes AI provider cost (2026-12-30) · [Evidence 1](<https://github.com/onlook-dev/onlook/blob/HEAD/README.md>)
- Mac compatibility: **yes** · Apple and Intel macOS (2026-12-30) · [Evidence 1](<https://github.com/onlook-dev/onlook/blob/HEAD/README.md>)
- Codex workflow: **yes** · Supports signed\-in Codex (2026-12-30) · [Evidence 1](<https://github.com/onlook-dev/onlook/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://news.ycombinator.com/item?id=50562320>)

### [Scuro](<https://github.com/frizzoot/scuro>)

**What it is:** repo · local · Experiment with a Linux microVM runtime for isolated development workloads\.

- **Setup:** Follow official release instructions on supported Linux ARM64/x86\_64 or Windows11 WSL2; inspect privilege requirements\.
- **Access and cost:** Apache source; local compute separate\.
- **License:** Apache\-2\.0
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** Alpha software, not certified security isolation\. No native macOS deployment claim\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, hacker\-news
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/frizzoot/Scuro>) · [Source 2](<https://github.com/frizzoot/Scuro/blob/HEAD/README.md>) · [Source 3](<https://github.com/frizzoot/Scuro/blob/HEAD/LICENSE.txt>) · [Source 4](<https://news.ycombinator.com/item?id=51057430>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://news.ycombinator.com/item?id=51057430>)

### [Swift Native](<https://github.com/cl3m/swift-native>)

**What it is:** repo · local · Experiment with SwiftUI\-style views on iOS and Android without custom webview interfaces\.

- **Setup:** Clone, install dependencies, run npm run doctor; Expo SDK 58, Swift and native toolchains required\.
- **Access and cost:** MIT source; development/distribution tools may have their own charges\.
- **License:** MIT
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** Alpha proof of concept, no npm release, not a reason to migrate an established native app\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, hacker\-news
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/cl3m/swift-native>) · [Source 2](<https://github.com/cl3m/swift-native/blob/HEAD/README.md>) · [Source 3](<https://github.com/cl3m/swift-native/blob/HEAD/LICENSE>) · [Source 4](<https://news.ycombinator.com/item?id=51049676>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://news.ycombinator.com/item?id=51049676>)

### [Teleharness](<https://github.com/al3x4kov/teleharness>)

**What it is:** repo · both · Control local coding CLI sessions via a self\-hosted web interface with separate worktree views\.

- **Setup:** Node\.js app with existing locally signed\-in agent CLIs; optional Docker sandbox/Temporal infrastructure\.
- **Access and cost:** Free source; existing provider usage and remote networking/hosting may cost\.
- **License:** MIT
- **Suggested model effort:** High
- **Limits / check first:** Do not expose CLI or files publicly; preserve per\-agent approval controls and secure LAN access\. Default\-branch commit dated 2026\-12\-28\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/al3x4kov/teleharness>) · [Source 2](<https://github.com/al3x4kov/teleharness/blob/HEAD/README.md>) · [Source 3](<https://github.com/al3x4kov/teleharness/commit/b0ef0ecb2788f936e73ccef295fbaab91e7055b6>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · README documents self\-hosted PWA, Codex handoff and macOS Seatbelt option\. (2026-12-30) · [Evidence 1](<https://github.com/al3x4kov/teleharness/blob/HEAD/README.md>)
- Browser-based: **yes** · README documents self\-hosted PWA, Codex handoff and macOS Seatbelt option\. (2026-12-30) · [Evidence 1](<https://github.com/al3x4kov/teleharness/blob/HEAD/README.md>)
- Codex workflow: **yes** · README documents self\-hosted PWA, Codex handoff and macOS Seatbelt option\. (2026-12-30) · [Evidence 1](<https://github.com/al3x4kov/teleharness/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/hesreallyhim/awesome-claude-code/issues/3936>)

### [TUIOS](<https://github.com/gaurav-gosain/tuios>)

**What it is:** repo · local · Organize long\-running terminal sessions and panes with resumable workspaces and status visibility\.

- **Setup:** Local TUI via Homebrew or documented package/build path; test separate terminals first\.
- **Access and cost:** Free local source; ordinary shell and model costs separate\.
- **License:** MIT
- **Suggested model effort:** Medium
- **Limits / check first:** A terminal multiplexer isn't a model supervisor or sandbox; take care not to expose terminal outputs\. Default\-branch commit dated 2026\-12\-29\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/gaurav-gosain/tuios>) · [Source 2](<https://github.com/Gaurav-Gosain/tuios>) · [Source 3](<https://github.com/Gaurav-Gosain/tuios/blob/HEAD/README.md>) · [Source 4](<https://github.com/Gaurav-Gosain/tuios/commit/56d48616c162571e3c6b1cfb363e722e99e69bfe>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · README explicitly supports macOS and Homebrew\. (2026-12-30) · [Evidence 1](<https://github.com/Gaurav-Gosain/tuios/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/jastfan/github-trending/blob/main/archives/2026-12/2026-12-13.md>)

### [Vibegarden](<https://github.com/lunox-work/vibegarden>)

**What it is:** repo · local · Inspect frontend routes and screenshots to keep generated UI work organized\.

- **Setup:** Run npx vibegarden in a reviewed Vite or Next project; inspect init modifications before accepting\.
- **Access and cost:** Apache source; development and agent costs separate\.
- **License:** Apache\-2\.0
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** Early implementation; read\-only inspection differs from init and some illustrated workflows remain aspirational\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, hacker\-news
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/lunox-work/vibegarden>) · [Source 2](<https://github.com/lunox-work/vibegarden/blob/HEAD/README.md>) · [Source 3](<https://github.com/lunox-work/vibegarden/blob/HEAD/LICENSE>) · [Source 4](<https://news.ycombinator.com/item?id=51084251>)

**Documented capabilities (missing = unknown):**

- Browser-based: **yes** · Browser route inspector (2026-12-30) · [Evidence 1](<https://github.com/lunox-work/vibegarden/blob/HEAD/README.md>)
- Codex workflow: **yes** · Codex plugin instructions (2026-12-30) · [Evidence 1](<https://github.com/lunox-work/vibegarden/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://news.ycombinator.com/item?id=51084251>)

### [VS Code source \(Code \- OSS\)](<https://github.com/microsoft/vscode>)

**What it is:** repo · local · Open\-source editor codebase behind VS Code; useful for extensions and editor development\.

- **Setup:** Use supported official build or packaged editor; marketplace and branded distribution have separate terms\.
- **Access and cost:** MIT source licenses do not automatically apply to branded binaries/extensions or paid Copilot\.
- **License:** MIT License
- **Suggested model effort:** Routine agent work needs only existing editor; no extra code clone unless developing extensions\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Local and cloud IDE
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/microsoft/vscode>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>)

### [Worktrunk](<https://github.com/max-sixty/worktrunk>)

**What it is:** repo · local · Create and organize separate Git worktrees for parallel agent changes without colliding in same checkout\.

- **Setup:** Local wt CLI, optional agent plugin and project hooks; inspect any hook commands before enabling\.
- **Access and cost:** Free local worktree management; model\-based optional functions use provider usage\.
- **License:** MIT OR Apache\-2\.0 \(upstream plugin manifest; GitHub labels Apache\-2\.0\)
- **Suggested model effort:** Medium
- **Limits / check first:** Merging and hooks can edit shared history or trigger commands; parallel work still requires scoped ownership and review\. Default\-branch commit dated 2026\-12\-29\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/max-sixty/worktrunk>) · [Source 2](<https://github.com/max-sixty/worktrunk/blob/HEAD/README.md>) · [Source 3](<https://github.com/max-sixty/worktrunk/commit/3d5c2d5491b66c5bebbc0135f857ea087edc39f8>) · [Source 4](<https://github.com/max-sixty/worktrunk/blob/main/plugins/worktrunk/.codex-plugin/plugin.json>)

**Documented capabilities (missing = unknown):**

- Codex workflow: **yes** · Official repo includes a Codex plugin manifest; user issue discusses practical CLI worktree switching\. (2026-12-30) · [Evidence 1](<https://github.com/max-sixty/worktrunk/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/max-sixty/worktrunk/issues/2761>)

## Documents, PDF &amp; OCR

### [Docling](<https://github.com/docling-project/docling>)

**What it is:** repo · local · Structured conversion of documents, reading order, tables and layout to formats useful for AI assistants\.

- **Setup:** Python; choose appropriate local pipeline and available device\.
- **Access and cost:** Free local code/models subject to model terms; optional hosted infrastructure\.
- **License:** MIT code; individual model licenses vary\.
- **Suggested model effort:** High
- **Limits / check first:** Math/table/layout extraction isn't infallible; verify outputs before clinical or educational use\.
- **Tags:** general, OCR &amp; document processing, OCR, PDF and document tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/docling-project/docling>) · [Source 2](<https://github.com/docling-project/docling/blob/HEAD/README.md>) · [Source 3](<https://github.com/docling-project/docling/blob/HEAD/LICENSE>)

### [doctr](<https://github.com/mindee/doctr>)

**What it is:** repo · local · Perform text detection and recognition in documents\.

- **Setup:** Install Python package and select compatible backend/model\.
- **Access and cost:** Local code; weights and compute separate
- **License:** Apache\-2\.0
- **Suggested model effort:** Medium for routine setup; High for difficult integration or review\. Recommendation, not a benchmark\.
- **Limits / check first:** Validate multilingual OCR and reading order against source\.
- **Tags:** documents &amp; ocr, local, Documents &amp; OCR, general, OCR, PDF and document tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/mindee/doctr>) · [Source 2](<https://github.com/mindee/doctr/blob/main/README.md>) · [Source 3](<https://github.com/mindee/doctr/blob/main/LICENSE>)

### [drawio\-mcp](<https://github.com/jgraph/drawio-mcp>)

**What it is:** repo · local · Generate editable diagrams from an MCP\-enabled workflow\.

- **Setup:** Choose official hosted MCP app, npm local server, or desktop integration\.
- **Access and cost:** Hosted app or local option; verify service terms\.
- **License:** AGPL\-3\.0 \(read terms\)
- **Suggested model effort:** Medium for routine setup; High for difficult integration or review\. Recommendation, not a benchmark\.
- **Limits / check first:** Review labels, layout and data semantics after generation\.
- **Tags:** documents &amp; diagramming, local, hosted, Documents &amp; diagramming
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/jgraph/drawio-mcp>) · [Source 2](<https://github.com/jgraph/drawio-mcp/blob/main/README.md>) · [Source 3](<https://github.com/jgraph/drawio-mcp/blob/main/LICENSE>)

### [excalidraw](<https://github.com/excalidraw/excalidraw>)

**What it is:** repo · local · Draw shareable editable diagrams and visual plans\.

- **Setup:** Use browser app or integrate package\.
- **Access and cost:** Local/browser; hosted commercial offerings separate
- **License:** MIT
- **Suggested model effort:** Medium for routine setup; High for difficult integration or review\. Recommendation, not a benchmark\.
- **Limits / check first:** Check export and collaboration requirements\.
- **Tags:** documents &amp; diagramming, local, hosted, Documents &amp; diagramming
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/excalidraw/excalidraw>) · [Source 2](<https://github.com/excalidraw/excalidraw/blob/master/README.md>) · [Source 3](<https://github.com/excalidraw/excalidraw/blob/master/LICENSE>) · [Source 4](<https://github.com/excalidraw/excalidraw/blob/HEAD/README.md>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · MIT self\-hostable editor\. (2026-12-30) · [Evidence 1](<https://github.com/excalidraw/excalidraw/blob/HEAD/README.md>)
- Free hosted use: **yes** · Public free editor at excalidraw\.com, separate paid Plus workspace\. (2026-12-30) · [Evidence 1](<https://github.com/excalidraw/excalidraw/blob/HEAD/README.md>)
- Offline use: **yes** · PWA explicitly supports offline use\. (2026-12-30) · [Evidence 1](<https://github.com/excalidraw/excalidraw/blob/HEAD/README.md>)
- Browser-based: **yes** · Web editor and embeddable React component\. (2026-12-30) · [Evidence 1](<https://github.com/excalidraw/excalidraw/blob/HEAD/README.md>)

### [Inkswell](<https://github.com/leethobbit/obsidian-inkswell-plugin>)

**What it is:** repo · local · Outline and organize long\-form fiction in local Markdown with a structured writing/publishing workflow\.

- **Setup:** Install Obsidian community plugin; configure local writing project\.
- **Access and cost:** Public repository; check third\-party model, app, provider and hardware costs separately\. No purchase or setup performed\.
- **License:** MIT
- **Suggested model effort:** High
- **Limits / check first:** Not an AI generation model; machine\-drafted translations may need editorial review\. Community announcement is discovery evidence; no independent runtime or security audit\.
- **Tags:** community\-discovery, obsidian\-forum
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/leethobbit/obsidian-inkswell-plugin>) · [Source 2](<https://github.com/leethobbit/obsidian-inkswell-plugin/blob/main/README.md>) · [Source 3](<https://github.com/leethobbit/obsidian-inkswell-plugin/blob/main/LICENSE>) · [Source 4](<https://forum.obsidian.md/t/inkswell-write-novels-series-web-serials-and-fanfiction-outline-track-and-compile-chapters-to-post-or-publish/123052>)

**Documented capabilities (missing = unknown):**

- Offline use: **yes** · README says no network calls, no telemetry, and local notes\. (2026-12-30) · [Evidence 1](<https://github.com/leethobbit/obsidian-inkswell-plugin/blob/main/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://forum.obsidian.md/t/inkswell-write-novels-series-web-serials-and-fanfiction-outline-track-and-compile-chapters-to-post-or-publish/123052>)

### [markitdown](<https://github.com/microsoft/markitdown>)

**What it is:** repo · local · Convert supported document formats into Markdown for downstream analysis\.

- **Setup:** Install Python package and optional extras\.
- **Access and cost:** Local core; optional integrations may cost
- **License:** MIT License
- **Suggested model effort:** Medium for routine setup; High for difficult integration or review\. Recommendation, not a benchmark\.
- **Limits / check first:** Conversion can lose layout or formula semantics\.
- **Tags:** documents &amp; ocr, local, Documents &amp; OCR, general, OCR, PDF and document tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/microsoft/markitdown>) · [Source 2](<https://github.com/microsoft/markitdown/blob/main/README.md>) · [Source 3](<https://github.com/microsoft/markitdown/blob/main/LICENSE>)

### [marp](<https://github.com/marp-team/marp>)

**What it is:** repo · local · Generate slides from Markdown and themes\.

- **Setup:** Choose Marp CLI/VS Code/editor integration\.
- **Access and cost:** Local; no service required
- **License:** MIT
- **Suggested model effort:** Medium for routine setup; High for difficult integration or review\. Recommendation, not a benchmark\.
- **Limits / check first:** Slide accessibility and layout still need review\.
- **Tags:** documents &amp; diagramming, local, Documents &amp; diagramming
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/marp-team/marp>) · [Source 2](<https://github.com/marp-team/marp/blob/main/README.md>) · [Source 3](<https://github.com/marp-team/marp/blob/main/LICENSE>)

### [OCRmyPDF](<https://github.com/ocrmypdf/ocrmypdf>)

**What it is:** repo · local · Add searchable text to scanned PDFs while preserving visible pages and searchable PDF output\.

- **Setup:** Install OCRmyPDF/Tesseract and needed languages \(Homebrew documented\)\.
- **Access and cost:** Free local\.
- **License:** MPL\-2\.0\.
- **Suggested model effort:** Medium
- **Limits / check first:** Existing hidden text and mixed\-image pages need deliberate mode choice; inspect page images/text\.
- **Tags:** general, OCR &amp; document processing, OCR, PDF and document tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/ocrmypdf/OCRmyPDF>) · [Source 2](<https://github.com/ocrmypdf/OCRmyPDF/blob/HEAD/README.md>) · [Source 3](<https://github.com/ocrmypdf/OCRmyPDF/blob/HEAD/LICENSE>)

### [OpenNotes](<https://github.com/mathnotes-app/opennotes>)

**What it is:** repo · local · Annotate PDFs and handwritten notes locally with Apple Pencil\.

- **Setup:** Use official iOS/iPadOS app; Android development requires native development client, not Expo Go\.
- **Access and cost:** Free open\-source app; Apache code\.
- **License:** Apache\-2\.0
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** Imported PDFs do not recreate editable strokes; test export and backups before moving notes\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, hacker\-news
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/mathnotes-app/OpenNotes>) · [Source 2](<https://github.com/mathnotes-app/OpenNotes/blob/HEAD/README.md>) · [Source 3](<https://github.com/mathnotes-app/OpenNotes/blob/HEAD/LICENSE>) · [Source 4](<https://news.ycombinator.com/item?id=50920818>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · Free local app (2026-12-30) · [Evidence 1](<https://github.com/mathnotes-app/OpenNotes/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://news.ycombinator.com/item?id=50920818>)

### [PaddleOCR](<https://github.com/paddlepaddle/paddleocr>)

**What it is:** repo · local · OCR/layout extraction for images and documents, especially mixed text and structure\.

- **Setup:** Python/PaddlePaddle or supported inference backend; choose language\-specific model\.
- **Access and cost:** Free local; optional service/GPU costs\.
- **License:** Apache\-2\.0 project code; individual models verify\.
- **Suggested model effort:** High
- **Limits / check first:** Accuracy varies with layout, script and model; preserve original scan and compare outputs\.
- **Tags:** general, OCR &amp; document processing, OCR, PDF and document tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/PaddlePaddle/PaddleOCR>) · [Source 2](<https://github.com/PaddlePaddle/PaddleOCR/blob/HEAD/README.md>) · [Source 3](<https://github.com/PaddlePaddle/PaddleOCR/blob/HEAD/LICENSE>)

### [Pandoc](<https://github.com/jgm/pandoc>)

**What it is:** repo · local · Convert structured documents and markup formats, including Markdown and DOCX\.

- **Setup:** Install official executable; some output formats need additional engines\.
- **Access and cost:** No model API needed; external document engines have own licenses\.
- **License:** GPL version 2 or later, with exceptions described in COPYRIGHT
- **Suggested model effort:** No reasoning for conversions; Medium for customized templates only\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, OCR, PDF and document tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/jgm/pandoc>) · [Source 2](<https://github.com/jgm/pandoc/blob/main/README.md>)

### [Paperwise](<https://github.com/zellux/paperwise>)

**What it is:** repo · unknown · Explore document organization, OCR and source\-grounded questions in a self\-hosted app\.

- **Setup:** Deploy as documented; configure extraction and model providers\.
- **Access and cost:** Public repository; check model licenses, hosting/hardware and optional provider fees before use\.
- **License:** See repository license text
- **Suggested model effort:** Medium
- **Limits / check first:** README and unarchived public repository verified; no installation or independent runtime benchmark\. Community discussion is discovery evidence, not a product\-quality endorsement\.
- **Tags:** community\-discovery, reddit, public repository
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/zellux/paperwise>) · [Source 2](<https://github.com/zellux/paperwise/blob/main/README.md>) · [Source 3](<https://www.reddit.com/r/Paperlessngx/comments/1teife4>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://www.reddit.com/r/Paperlessngx/comments/1teife4>)

### [PDF Search Kit](<https://github.com/itsdways/pdf-search-kit>)

**What it is:** repo · local · Check whether PDF text is searchable; spot scanned\-only and mixed\-text pages; use Nepali Unicode checks\.

- **Setup:** Python 3\.10\+ virtual environment; install requirements\.txt to build and verify fixtures\. For the local searchability checker install requirements\-nepali\.txt, then run python searchability\_server\.py or python check\_searchability\.py file\.pdf\.
- **Access and cost:** Free local MIT source; dependencies retain licenses\.
- **License:** MIT
- **Suggested model effort:** Suggested: Medium for routing pages; High for difficult OCR/Unicode cases\.
- **Limits / check first:** The checker is read\-only; it flags likely image\-only or mixed\-text pages, does not add OCR, and cannot guarantee OCR or document\-search accuracy\. Dependency setup needs internet; routine use does not\.
- **Tags:** community, local, verified source, Documents &amp; OCR
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/itsdways/pdf-search-kit>) · [Source 2](<https://github.com/itsdways/pdf-search-kit#readme>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · MIT\-licensed source; local fixture builder and read\-only checker; dependency licenses and hardware separate\. (2026-12-30) · [Evidence 1](<https://github.com/itsdways/pdf-search-kit#readme>)
- Offline use: **yes** · README explicitly states no network is needed after dependency installation; PDF checking remains local\. (2026-12-30) · [Evidence 1](<https://github.com/itsdways/pdf-search-kit#readme>)
- Browser-based: **yes** · The optional local server provides a browser interface over loopback, without uploading a PDF to a remote service\. (2026-12-30) · [Evidence 1](<https://github.com/itsdways/pdf-search-kit#readme>)

### [PyMuPDF](<https://github.com/pymupdf/pymupdf>)

**What it is:** repo · local · Fast PDF text extraction, page rendering, crop coordinates and editing from Python\.

- **Setup:** Install package; use file\-safe, tested transformations\.
- **Access and cost:** AGPL and separate commercial licensing options; Office extension requires a distinct license key for full capability\. Review licensing before proprietary distribution\.
- **License:** GNU Affero General Public License v3\.0
- **Suggested model effort:** No AI needed for valid text\-layer extraction or exact figure cropping\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, OCR, PDF and document tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/pymupdf/PyMuPDF>)

### [slidev](<https://github.com/slidevjs/slidev>)

**What it is:** repo · local · Build developer\-focused presentations with Markdown and web components\.

- **Setup:** Create project with Node tooling\.
- **Access and cost:** Local/browser; hosting separate
- **License:** MIT
- **Suggested model effort:** Medium for routine setup; High for difficult integration or review\. Recommendation, not a benchmark\.
- **Limits / check first:** Export compatibility and build dependencies vary\.
- **Tags:** documents &amp; diagramming, local, Documents &amp; diagramming
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/slidevjs/slidev>) · [Source 2](<https://github.com/slidevjs/slidev/blob/main/README.md>) · [Source 3](<https://github.com/slidevjs/slidev/blob/main/LICENSE>)

### [SmallDocs](<https://github.com/espressoplease/smalldocs>)

**What it is:** repo · unknown · Read Markdown locally and selectively share links\.

- **Setup:** Use documented app or local setup; check sharing privacy\.
- **Access and cost:** Public repository; check model licenses, hosting/hardware and optional provider fees before use\.
- **License:** Elastic\-2\.0 \(source\-available\)
- **Suggested model effort:** Medium
- **Limits / check first:** Elastic License 2\.0 restricts hosted/managed\-service redistribution; cloud sharing differs from local URL mode\. Community discussion is discovery evidence, not a product\-quality endorsement\.
- **Tags:** community\-discovery, reddit, public repository
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/espressoplease/smalldocs>) · [Source 2](<https://github.com/espressoplease/smalldocs/blob/main/README.md>) · [Source 3](<https://github.com/espressoplease/smalldocs/blob/main/LICENSE>) · [Source 4](<https://www.reddit.com/r/opensourcealternative/comments/1v1eart>)

**Documented capabilities (missing = unknown):**

- Browser-based: **yes** · README describes Markdown rendering in browser\. (2026-12-30) · [Evidence 1](<https://github.com/espressoplease/smalldocs/blob/main/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://www.reddit.com/r/opensourcealternative/comments/1v1eart>)

### [surya](<https://github.com/datalab-to/surya>)

**What it is:** repo · local · Extract text, layout and reading order from scanned documents\.

- **Setup:** Install surya\-ocr; use supported vLLM, llama\.cpp or MLX inference backend and download weights\.
- **Access and cost:** Local backend supported; managed API priced separately; weight terms and hardware costs separate\.
- **License:** Apache\-2\.0 code; model weights under modified OpenRAIL\-M with restrictions\. Verify exact model license separately\.
- **Suggested model effort:** Medium for routine setup; High for difficult integration or review\. Recommendation, not a benchmark\.
- **Limits / check first:** OCR mistakes remain possible; review high\-stakes docs\.
- **Tags:** documents &amp; ocr, local, Documents &amp; OCR, general, OCR, PDF and document tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/datalab-to/surya>) · [Source 2](<https://github.com/datalab-to/surya/blob/master/README.md>) · [Source 3](<https://github.com/datalab-to/surya/blob/master/LICENSE>) · [Source 4](<https://github.com/datalab-to/surya/blob/master/MODEL_LICENSE>)

### [Surya OCR](<https://github.com/vikparuchuri/surya>)

**What it is:** repo · local · Local document parsing via current lightweight client connected to an OCR model server; useful for image\-heavy pages\.

- **Setup:** Current README documents llama\.cpp or MLX VLM on Apple Silicon/CPU, vLLM container on NVIDIA\.
- **Access and cost:** Free for eligible local/model uses; hosted Datalab plan optional with conditions\.
- **License:** Apache\-2\.0 client; model weights modified OpenRAIL\-M license with separate commercial terms\.
- **Suggested model effort:** High
- **Limits / check first:** Do not assume unrestricted commercial use; model license and server setup differ from older Surya releases\.
- **Tags:** general, OCR &amp; document processing
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/VikParuchuri/surya>) · [Source 2](<https://github.com/VikParuchuri/surya/blob/HEAD/README.md>) · [Source 3](<https://github.com/VikParuchuri/surya/blob/HEAD/LICENSE>) · [Source 4](<https://github.com/VikParuchuri/surya/blob/HEAD/MODEL_LICENSE>)

### [Tesseract](<https://github.com/tesseract-ocr/tesseract>)

**What it is:** repo · local · Offline printed\-text OCR for PDF scans, text extraction, document search and caption workflows\.

- **Setup:** Install Tesseract and appropriate traineddata; supports many languages\.
- **Access and cost:** Free local CPU\.
- **License:** Apache\-2\.0 core; language data repository terms verify\.
- **Suggested model effort:** Medium
- **Limits / check first:** Nepali requires correct language data and verification of Unicode rendering; mixed layout needs pre\-processing\.
- **Tags:** general, OCR &amp; document processing, OCR, PDF and document tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/tesseract-ocr/tesseract>) · [Source 2](<https://github.com/tesseract-ocr/tesseract/blob/HEAD/README.md>) · [Source 3](<https://github.com/tesseract-ocr/tesseract/blob/HEAD/LICENSE>)

### [Verso Inline](<https://github.com/jerrychaox/verso-inline-ai>)

**What it is:** repo · unknown · Edit Markdown in place with reviewable diffs and preserve linked PDF figure crops\.

- **Setup:** Install plugin; configure supported local endpoint, CLI or own API key\.
- **Access and cost:** Public repository; check third\-party model, app, provider and hardware costs separately\. No purchase or setup performed\.
- **License:** Source\-available proprietary \(review/personal\-use terms\)
- **Suggested model effort:** High
- **Limits / check first:** Source\-available, not open\-source; limited hosted trials are not an ongoing free tier\. Local CLI bridge may still use hosted inference\. Community announcement is discovery evidence; no independent runtime or security audit\.
- **Tags:** community\-discovery, obsidian\-forum
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/jerrychaox/verso-inline-ai>) · [Source 2](<https://github.com/JerryChaox/verso-inline-ai>) · [Source 3](<https://github.com/JerryChaox/verso-inline-ai/blob/main/README.md>) · [Source 4](<https://github.com/JerryChaox/verso-inline-ai/blob/main/LICENSE>) · [Source 5](<https://forum.obsidian.md/t/verso-inline-ai-inline-editing-with-rendered-diffs-and-split-screen-pdf-linking/122477>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · README says local AI usage is free with user\-supplied model/endpoint; provider costs separate\. (2026-12-30) · [Evidence 1](<https://github.com/JerryChaox/verso-inline-ai/blob/main/README.md>)
- Codex workflow: **yes** · README explicitly documents Codex CLI integration\. (2026-12-30) · [Evidence 1](<https://github.com/JerryChaox/verso-inline-ai/blob/main/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://forum.obsidian.md/t/verso-inline-ai-inline-editing-with-rendered-diffs-and-split-screen-pdf-linking/122477>)

## Games, shaders &amp; graphics

### [8,848 — Everest](<https://everest.cohesivity.app>)

**What it is:** site · unknown · Mountaineering\-inspired interactive presentation reference\.

- **Setup:** Unknown — verify before use
- **Access and cost:** HTTP 200; primary page title confirmed
- **License:** Not an open\-source repository; see linked creator/product terms
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Not played or profiled; no source reuse rights verified\.
- **Tags:** general, Game examples and learning
- **Primary-source evidence (2026-12-30):** [Source 1](<https://everest.cohesivity.app>)

### [8th Wall A\-Frame Image Targets](<https://github.com/8thwall/aframe-image-targets-example>)

**What it is:** repo · unknown · A browser image\-target AR example showing how to attach graphics to physical targets\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Public example and deployed demo
- **License:** Custom Niantic Spatial XR Engine License Agreement
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Custom commercial, redistribution and derivative\-use restrictions; inspect license rather than assume open\-source rights\.
- **Tags:** general, AR and interactive graphics
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/8thwall/aframe-image-targets-example>)

### [Alpenglow](<https://alpenglow.envoy1084.xyz>)

**What it is:** site · unknown · Kayaking experience set on a Swiss lake; reference for natural water and calm pacing\.

- **Setup:** Unknown — verify before use
- **Access and cost:** HTTP 200; primary landing page title confirmed
- **License:** Not an open\-source repository; see linked creator/product terms
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Landing page reference, not a source\-code repository; downloadable build not tested\.
- **Tags:** general, Game examples and learning
- **Primary-source evidence (2026-12-30):** [Source 1](<https://alpenglow.envoy1084.xyz>)

### [Arctic Drive](<https://arcticdrive.becodemy.com>)

**What it is:** site · unknown · Cold\-weather driving presentation reference\.

- **Setup:** Unknown — verify before use
- **Access and cost:** HTTP 200; title Arctic Drive
- **License:** Not an open\-source repository; see linked creator/product terms
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Not played or profiled; no source reuse rights verified\.
- **Tags:** general, Game examples and learning
- **Primary-source evidence (2026-12-30):** [Source 1](<https://arcticdrive.becodemy.com>)

### [Astra Scene Lab](<https://github.com/itsdways/astra-scene-lab>)

**What it is:** repo · local · Use a customizable original 3D character rig with motion curves, three shader swatches and SVG icons\.

- **Setup:** Node\.js 22\.12\+, npm ci, npm run dev, WebGL 2 browser\.
- **Access and cost:** Free local MIT source; dependencies retain licenses\.
- **License:** MIT
- **Suggested model effort:** Suggested: High for integration or realistic visuals; Medium for reuse\.
- **Limits / check first:** Not a complete game engine, photorealistic asset pack, or skinned mesh exporter\.
- **Tags:** community, local, verified source, 3D, graphics &amp; games
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/itsdways/astra-scene-lab>)

### [Awesome GPT\-6\.3 Astra Games](<https://github.com/jackchen-me/awesome-gpt-6.3-astra-games>)

**What it is:** repo · unknown · Links to public Astra\-built games, creator posts, and prompts where provided\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Public directory \(475 listings as of Dec 26 per readme\)
- **License:** CC0\-1\.0 applies to directory; linked games retain their own rights
- **Suggested model effort:** Medium \(suggested reasoning effort; not benchmarked\)
- **Limits / check first:** Use as a pointer to creators; do not reuse any linked game assets or source without checking that project's terms\. Reference discovery; separately verify each code and media license\.
- **Tags:** general, Game examples and learning, Creative reference libraries
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/JackChen-me/awesome-gpt-6.3-astra-games>)

### [awesome\-astra\-prompts](<https://github.com/tripogrowthlab/awesome-astra-prompts>)

**What it is:** repo · unknown · Catalogs Astra\-oriented 3D examples and references for research\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Public repository metadata verified December 30, 2026
- **License:** License file present; terms not verified
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Follow listed creators; reuse rights apply per original example\.
- **Tags:** general, Game examples and learning
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/TripoGrowthLab/awesome-astra-prompts>) · [Source 2](<https://x.com/renproton/status/2134008163154403406>)

### [Babylon\.js](<https://github.com/babylonjs/babylon.js>)

**What it is:** repo · local · Web 3D engine with scene tools, materials, character animation and WebGPU/WebGL support\.

- **Setup:** npm modular packages or documented starter; browser runtime\.
- **Access and cost:** Free local/browser\.
- **License:** Apache\-2\.0\.
- **Suggested model effort:** High \(suggested reasoning effort; not benchmarked\)
- **Limits / check first:** Mesh, physics and shader features need target\-backend verification\. Alternative for greenfield browser projects; not a mandatory migration\.
- **Tags:** general, Browser game graphics, Game architecture
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/BabylonJS/Babylon.js>) · [Source 2](<https://github.com/BabylonJS/Babylon.js/blob/HEAD/readme.md>) · [Source 3](<https://github.com/BabylonJS/Babylon.js/blob/HEAD/license.md>) · [Source 4](<https://x.com/everyonebpup/status/2137120456121409974>)

### [bang\-motion](<https://github.com/bangtutorial/bang-motion>)

**What it is:** repo · unknown · Support code\-driven motion design for short promos and explainers in HTML\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Public repository metadata verified December 30, 2026
- **License:** MIT
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Adapt ideas to original assets and brand guidelines; test export\.
- **Tags:** general, Motion graphics and video
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/bangtutorial/bang-motion>) · [Source 2](<https://x.com/0xpromptz/status/2133940464193507428>)

### [Bevy](<https://github.com/bevyengine/bevy>)

**What it is:** repo · local · Rust\-based ECS game engine with modular graphics/audio and code\-oriented game systems\.

- **Setup:** Rust/Cargo and supported graphics drivers\.
- **Access and cost:** Free local\.
- **License:** MIT or Apache\-2\.0 dual license for most code\.
- **Suggested model effort:** High \(suggested reasoning effort; not benchmarked\)
- **Limits / check first:** Engine APIs can change between versions; use pinning and target\-device tests\. Native game architecture experiments; compare deployment cost\.
- **Tags:** general, Game engine, Game architecture
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/bevyengine/bevy>) · [Source 2](<https://github.com/bevyengine/bevy/blob/HEAD/README.md>) · [Source 3](<https://github.com/bevyengine/bevy/blob/HEAD/LICENSE-MIT>) · [Source 4](<https://github.com/bevyengine/bevy/blob/HEAD/LICENSE-APACHE>) · [Source 5](<https://x.com/everyonebpup/status/2137120456121409974>)

### [Box2D](<https://github.com/erincatto/box2d>)

**What it is:** repo · local · Collision, joints and rigid\-body simulation for 2D games, interaction and animation prototypes\.

- **Setup:** C/C\+\+ integration or separately maintained language bindings\.
- **Access and cost:** Free local library\.
- **License:** MIT\.
- **Suggested model effort:** Medium
- **Limits / check first:** 2D physics only; tune timestep and collisions before gameplay claims\.
- **Tags:** general, Game physics
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/erincatto/box2d>) · [Source 2](<https://github.com/erincatto/box2d/blob/HEAD/README.md>) · [Source 3](<https://github.com/erincatto/box2d/blob/HEAD/LICENSE>)

### [Box3D WASM](<https://github.com/monteslu/box3d-wasm>)

**What it is:** repo · local · Use a WASM port of Box3D for rigid\-body simulation in browser games\.

- **Setup:** Use repository WASM build/example and Three\.js adapter\.
- **Access and cost:** Public code visible; commercial rights/cost not verified\.
- **License:** License not identified by primary repository metadata; verify explicit terms before reuse\.
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** Experimental integration; performance and physics behavior need own tests\. Repository page verified; last maintenance date not independently established\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/monteslu/box3d-wasm>) · [Source 2](<https://discourse.threejs.org/t/preferred-physics-engine-cannon-js-ammo-js-diy/1565/22>)

**Documented capabilities (missing = unknown):**

- Browser-based: **yes** · Browser runtime or web interface described by maintainers\. (2026-12-30) · [Evidence 1](<https://github.com/monteslu/box3d-wasm>) · [Evidence 2](<https://discourse.threejs.org/t/preferred-physics-engine-cannon-js-ammo-js-diy/1565/22>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://discourse.threejs.org/t/preferred-physics-engine-cannon-js-ammo-js-diy/1565/22>)

### [Building a photorealistic browser game with Astra](<https://developers.openai.com/blog/building-afterlight-with-astra>)

**What it is:** docs · unknown · Technical case study of lighting, reflections and playable visual iteration\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Official OpenAI article loaded
- **License:** Not an open\-source repository; see linked creator/product terms
- **Suggested model effort:** Medium \(suggested reasoning effort; not benchmarked\)
- **Limits / check first:** Case study rather than a guarantee of photorealism; benchmark representative scenes\. Compare matched screenshots and movement, then change the smallest visual defect\.
- **Tags:** general, Game engines and learning, Creative engineering guides, Coding agents &amp; skills
- **Primary-source evidence (2026-12-30):** [Source 1](<https://developers.openai.com/blog/building-afterlight-with-astra>)

### [Changthang — Tibet](<https://tibet.hashneuron.space>)

**What it is:** site · unknown · Scenic road experience with an initial short route and optional further traversal\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Primary game page loaded
- **License:** Not an open\-source repository; see linked creator/product terms
- **Suggested model effort:** Medium \(suggested reasoning effort; not benchmarked\)
- **Limits / check first:** Useful release pacing reference; no asset or source reuse rights verified\. Launch and expansion strategy only for current lake gameplay scope\.
- **Tags:** general, Game examples and learning, Playable development references
- **Primary-source evidence (2026-12-30):** [Source 1](<https://tibet.hashneuron.space>)

### [claude\-animation\-skills](<https://github.com/artemnovitckii/claude-animation-skills>)

**What it is:** repo · unknown · Guidance for several styles of procedural animation and short\-form video\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Public repository metadata verified December 30, 2026
- **License:** MIT
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Avoid imitating protected characters, brands or distinctive third\-party artwork\.
- **Tags:** general, Motion graphics and video
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/artemnovitckii/claude-animation-skills>) · [Source 2](<https://x.com/renproton/status/2134008163154403406>)

### [EulerJS](<https://github.com/qusaialbonni/eulerjs>)

**What it is:** repo · local · Prototype Three\.js rigid\-body simulation with collision and constraints\.

- **Setup:** Install package and use Three\.js examples\.
- **Access and cost:** Free local code under MIT; dependencies and assets may carry separate terms\.
- **License:** MIT
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** Author notes incomplete continuous collision and controller support\. Last repository push 2026\-11\-03\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/QusaiAlbonni/eulerjs>) · [Source 2](<https://discourse.threejs.org/t/eulerjs-rigid-body-physics-built-for-three-js-with-cannon-ess-ease-and-physics-you-can-trust/95815>)

**Documented capabilities (missing = unknown):**

- Browser-based: **yes** · Browser runtime or web interface described by maintainers\. (2026-12-30) · [Evidence 1](<https://github.com/QusaiAlbonni/eulerjs>) · [Evidence 2](<https://discourse.threejs.org/t/eulerjs-rigid-body-physics-built-for-three-js-with-cannon-ess-ease-and-physics-you-can-trust/95815>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://discourse.threejs.org/t/eulerjs-rigid-body-physics-built-for-three-js-with-cannon-ess-ease-and-physics-you-can-trust/95815>)

### [Feather Engine](<https://github.com/mariojgt/featherengine>)

**What it is:** repo · local · Prototype 3D browser games with visual scripting and live preview\.

- **Setup:** Follow engine editor setup; use a disposable project\.
- **Access and cost:** Free local code under MIT; dependencies and assets may carry separate terms\.
- **License:** MIT
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** Early engine, not a proven replacement for established projects\. Last repository push 2026\-10\-08\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/mariojgt/featherEngine>) · [Source 2](<https://discourse.threejs.org/t/github-mariojgt-featherengine-agentic-browser-based-3d-game-engine-editor-with/92049>)

**Documented capabilities (missing = unknown):**

- Browser-based: **yes** · Browser runtime or web interface described by maintainers\. (2026-12-30) · [Evidence 1](<https://github.com/mariojgt/featherEngine>) · [Evidence 2](<https://discourse.threejs.org/t/github-mariojgt-featherengine-agentic-browser-based-3d-game-engine-editor-with/92049>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://discourse.threejs.org/t/github-mariojgt-featherengine-agentic-browser-based-3d-game-engine-editor-with/92049>)

### [Forge Godot](<https://github.com/gamesmiths-guild/forge-godot>)

**What it is:** repo · local · Add reusable gameplay attributes, abilities and effects\.

- **Setup:** Install Godot plug\-in; follow example scenes\.
- **Access and cost:** Free local code under MIT; dependencies and assets may carry separate terms\.
- **License:** MIT
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** Multiplayer and replication not implemented in author discussion\. Repository page verified; last maintenance date not independently established\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/gamesmiths-guild/forge-godot>) · [Source 2](<https://forum.godotengine.org/t/does-godot-have-an-equivalent-to-unreal-engines-gas/130063>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://forum.godotengine.org/t/does-godot-have-an-equivalent-to-unreal-engines-gas/130063>)

### [Forge Studio](<https://github.com/kinaforge-studio/forge-studio>)

**What it is:** repo · local · Inspect and edit a running Three\.js scene and export non\-destructive patches\.

- **Setup:** Install desktop editor or browser proxy; point at a local app\.
- **Access and cost:** MIT local editor; hosting/application dependencies separate\.
- **License:** MIT
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** Live attachment depends on renderer hooks; test on a copy\. Last repository push 2026\-12\-05\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/Kinaforge-studio/forge-studio>) · [Source 2](<https://discourse.threejs.org/t/forge-studio-an-open-source-visual-scene-editor-for-live-three-js-apps/98657>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://discourse.threejs.org/t/forge-studio-an-open-source-visual-scene-editor-for-live-three-js-apps/98657>)

### [Game Development Cheat Sheet](<https://gamedev-cheatsheet.com>)

**What it is:** docs · unknown · Interactive visual explanations of common game\-development concepts\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Primary reference page loaded
- **License:** Not an open\-source repository; see linked creator/product terms
- **Suggested model effort:** Medium \(suggested reasoning effort; not benchmarked\)
- **Limits / check first:** Educational reference, not a source package; implementation details vary by engine\. Translate visual complaints to specific debugging tasks\.
- **Tags:** general, Game engines and learning, Creative engineering guides, Coding agents &amp; skills
- **Primary-source evidence (2026-12-30):** [Source 1](<https://gamedev-cheatsheet.com>)

### [GLSL Studies](<https://github.com/gokayfem/glsl-studies>)

**What it is:** repo · unknown · A large collection of animated shader studies, including texture, weather, optics and environment effects\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Public shader sources and previews
- **License:** MIT; check credits for adapted studies
- **Suggested model effort:** High \(suggested reasoning effort; not benchmarked\)
- **Limits / check first:** A single attractive shader does not guarantee viable scene\-level performance\. Start from one verified visual study, then independently verify output costs\.
- **Tags:** general, Shaders and graphics, Rendering and effects
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/gokayfem/glsl-studies>) · [Source 2](<https://x.com/anstapnever/status/2132463829544222974>)

### [glslViewer](<https://github.com/patriciogonzalezvivo/glslviewer>)

**What it is:** repo · local · Local live GLSL preview for procedural textures, scenes, fragment shaders and experimentation\.

- **Setup:** Build/install using upstream platform guides; GPU/OpenGL context\.
- **Access and cost:** Free local\.
- **License:** BSD\-3\-Clause license\.
- **Suggested model effort:** Medium
- **Limits / check first:** Shader compatibility varies by context; export/port manually for target engine\.
- **Tags:** general, Shader authoring &amp; graphics
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/patriciogonzalezvivo/glslViewer>) · [Source 2](<https://github.com/patriciogonzalezvivo/glslViewer/blob/HEAD/README.md>) · [Source 3](<https://github.com/patriciogonzalezvivo/glslViewer/blob/HEAD/LICENSE>)

### [glTF Asset Receipt](<https://github.com/itsdways/gltf-asset-receipt>)

**What it is:** repo · local · Check exact self\-contained GLB export with Khronos validator, required named clips and atomic hash\-bound report\.

- **Setup:** Node\.js 20\+; npm ci \-\-ignore\-scripts; local filesystem hard links\.
- **Access and cost:** Free MIT source with Apache\-2\.0 dependency\.
- **License:** MIT
- **Suggested model effort:** Suggested: Medium for CLI workflow; High for correcting model problems\.
- **Limits / check first:** Named clips do not guarantee good motion, rigging or renderer compatibility\.
- **Tags:** community, local, verified source, 3D, graphics &amp; games
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/itsdways/gltf-asset-receipt>)

### [Godot](<https://github.com/godotengine/godot>)

**What it is:** repo · local · Open game engine for 2D/3D, scripting, animation and platform export\.

- **Setup:** Download editor/export templates; GDScript or C\#\.
- **Access and cost:** Free local; optional third\-party services/assets\.
- **License:** MIT\.
- **Suggested model effort:** High \(suggested reasoning effort; not benchmarked\)
- **Limits / check first:** Web exports have renderer/browser constraints; verify native and web separately\. Native or web prototypes with platform\-dependent renderer limits\.
- **Tags:** general, Game engine, Game architecture
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/godotengine/godot>) · [Source 2](<https://github.com/godotengine/godot/blob/HEAD/README.md>) · [Source 3](<https://github.com/godotengine/godot/blob/HEAD/LICENSE.txt>) · [Source 4](<https://x.com/everyonebpup/status/2137120456121409974>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · MIT engine explicitly free and open source\. (2026-12-30) · [Evidence 1](<https://github.com/godotengine/godot/blob/HEAD/README.md>)
- Mac compatibility: **yes** · Desktop macOS export and support documented\. (2026-12-30) · [Evidence 1](<https://github.com/godotengine/godot/blob/HEAD/README.md>)

### [Godot Glitch Intro](<https://github.com/kraasch/godot-glitch-intro>)

**What it is:** repo · local · Create customizable glitch\-style game startup transitions\.

- **Setup:** Install Godot plugin and configure intro scene\.
- **Access and cost:** Free local code under MIT; dependencies and assets may carry separate terms\.
- **License:** MIT
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** Visual effect only; check flashing suitability and accessibility\. Last repository push 2026\-02\-04\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/kraasch/godot-glitch-intro>) · [Source 2](<https://forum.godotengine.org/t/glitch-intro-as-godot-plugin/132495>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://forum.godotengine.org/t/glitch-intro-as-godot-plugin/132495>)

### [Godot Tween Shortcut](<https://github.com/airotto/godot-tween-shortcut>)

**What it is:** repo · local · Preview easing and insert tween parameters into scripts\.

- **Setup:** Install Godot editor plug\-in\.
- **Access and cost:** Free local code under MIT; dependencies and assets may carry separate terms\.
- **License:** MIT
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** Convenience tool; still review motion/timing visually\. Last repository push 2026\-12\-12\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/airotto/Godot-Tween-Shortcut>) · [Source 2](<https://forum.godotengine.org/t/tween-shortcut-a-plugin-that-lets-you-visually-select-a-tween-from-within-the-script-editor-and-insert-it-into-your-code/137721>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://forum.godotengine.org/t/tween-shortcut-a-plugin-that-lets-you-visually-select-a-tween-from-within-the-script-editor-and-insert-it-into-your-code/137721>)

### [Half Breath / Thin Air](<https://half-breath.kviskr.workers.dev?chapter=thinair>)

**What it is:** site · unknown · Mountain atmosphere, scale and first\-person movement reference\.

- **Setup:** Unknown — verify before use
- **Access and cost:** HTTP 200; primary page title confirmed
- **License:** Not an open\-source repository; see linked creator/product terms
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Fictional game reference only\. No source/asset reuse rights verified\.
- **Tags:** general, Game examples and learning
- **Primary-source evidence (2026-12-30):** [Source 1](<https://half-breath.kviskr.workers.dev?chapter=thinair>)

### [High Pass](<https://furka.alexmichael.net>)

**What it is:** site · unknown · Mountain\-driving example with accessible map\-selection and graphics controls\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Primary game page loaded
- **License:** Not an open\-source repository; see linked creator/product terms
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Benchmark route pacing and controls; no asset reuse rights verified\.
- **Tags:** general, Game examples and learning
- **Primary-source evidence (2026-12-30):** [Source 1](<https://furka.alexmichael.net>)

### [highwater](<https://github.com/0xcodez/highwater>)

**What it is:** repo · unknown · A public Three\.js adventure project worth inspecting for world and traversal implementation\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Public repository metadata verified December 30, 2026
- **License:** No repo license verified
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Use as reference; no reuse rights assumed\.
- **Tags:** general, Game examples and learning
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/0xCodez/highwater>) · [Source 2](<https://x.com/0xmovez/status/2134006314221416458>)

### [Hydra](<https://github.com/hydra-synth/hydra>)

**What it is:** repo · local · JavaScript/WebGL live\-coded visual feedback and compositing for original abstract motion graphics\.

- **Setup:** Use browser editor or npm code integration; compatible WebGL context\.
- **Access and cost:** Free local/browser\.
- **License:** AGPL\-3\.0\.
- **Suggested model effort:** Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\.
- **Limits / check first:** Abstract procedural visuals, not 3D PBR or physically realistic simulation\. README and repository identity checked; no installation, technical benchmark, or pricing verification performed\.
- **Tags:** general, Live visuals &amp; shaders, animation &amp; motion graphics, Animation &amp; motion graphics, 3D modeling &amp; animation
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/hydra-synth/hydra>) · [Source 2](<https://github.com/hydra-synth/hydra/blob/HEAD/README.md>) · [Source 3](<https://github.com/hydra-synth/hydra/blob/HEAD/LICENSE>) · [Source 4](<https://github.com/hydra-synth/hydra/blob/main/README.md>) · [Source 5](<https://github.com/hydra-synth/hydra/blob/main/LICENSE>)

### [Islets of Langerhans](<https://opengame.io/@0xdeadf1sh/islets-of-langerhans>)

**What it is:** site · unknown · Interactive educational game example using a physiology theme\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Primary OpenGame listing loaded
- **License:** Not an open\-source repository; see linked creator/product terms
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Educational reference only; verify medical claims separately\.
- **Tags:** general, Game examples and learning
- **Primary-source evidence (2026-12-30):** [Source 1](<https://opengame.io/@0xdeadf1sh/islets-of-langerhans>)

### [JSlug](<https://github.com/manthrax/jslug>)

**What it is:** repo · local · Render font curves directly on GPU for scalable Three\.js world text\.

- **Setup:** Use repository Three\.js integration examples\.
- **Access and cost:** Public code visible; commercial rights/cost not verified\.
- **License:** License not identified by primary repository metadata; verify explicit terms before reuse\.
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** Complex font shaping and shader compatibility need testing; font rights separate\. Repository page verified; last maintenance date not independently established\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/manthrax/JSlug>) · [Source 2](<https://discourse.threejs.org/t/three-slugtext-gpu-text-renderer/90599>)

**Documented capabilities (missing = unknown):**

- Browser-based: **yes** · Browser runtime or web interface described by maintainers\. (2026-12-30) · [Evidence 1](<https://github.com/manthrax/JSlug>) · [Evidence 2](<https://discourse.threejs.org/t/three-slugtext-gpu-text-renderer/90599>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://discourse.threejs.org/t/three-slugtext-gpu-text-renderer/90599>)

### [Last Chair](<https://lastchair.dev>)

**What it is:** site · unknown · Skiing and snowboarding reference with varied mountain environments\.

- **Setup:** Unknown — verify before use
- **Access and cost:** HTTP 200; primary page title confirmed
- **License:** Not an open\-source repository; see linked creator/product terms
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Not played or profiled; no source reuse rights verified\.
- **Tags:** general, Game examples and learning
- **Primary-source evidence (2026-12-30):** [Source 1](<https://lastchair.dev>)

### [Lone Road: Canyon Country](<https://loneroadgame.com>)

**What it is:** site · unknown · Desert driving and canyon scene reference\.

- **Setup:** Unknown — verify before use
- **Access and cost:** HTTP 200; primary title confirmed
- **License:** Not an open\-source repository; see linked creator/product terms
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Do not infer availability of a public build from landing page alone\.
- **Tags:** general, Game examples and learning
- **Primary-source evidence (2026-12-30):** [Source 1](<https://loneroadgame.com>)

### [make\-the\-film](<https://github.com/jamesdimachkie/make-the-film>)

**What it is:** repo · unknown · Organize short\-film briefs into synchronized picture and audio workflows\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Public repository metadata verified December 30, 2026
- **License:** Apache\-2\.0
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Treat it as production guidance rather than a guarantee of finished cinema quality\.
- **Tags:** general, Motion graphics and video
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/JamesDimachkie/make-the-film>) · [Source 2](<https://x.com/0xpromptz/status/2133940464193507428>)

### [Material Maker](<https://github.com/rodzill4/material-maker>)

**What it is:** repo · local · Node\-based PBR procedural texture and material authoring for games or Blender\.

- **Setup:** Download packaged version, Homebrew also documented for Mac\.
- **Access and cost:** Free local\.
- **License:** MIT unless otherwise specified\.
- **Suggested model effort:** Medium
- **Limits / check first:** Generated maps still need correct color\-space/UV/material assignment\. Reusable PBR surfaces for worlds and props\.
- **Tags:** general, Procedural materials, 3D asset authoring, 3D modeling &amp; animation
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/RodZill4/material-maker>) · [Source 2](<https://github.com/RodZill4/material-maker/blob/HEAD/README.md>) · [Source 3](<https://github.com/RodZill4/material-maker/blob/HEAD/LICENSE.md>) · [Source 4](<https://x.com/everyonebpup/status/2137120456121409974>)

### [Matter\.js](<https://github.com/liabru/matter-js>)

**What it is:** repo · local · JavaScript 2D physical interactions, rigid bodies and constraints for browser games or visual experiments\.

- **Setup:** npm/browser script; supply geometry and scene stepping\.
- **Access and cost:** Free local/browser library\.
- **License:** MIT\.
- **Suggested model effort:** Medium
- **Limits / check first:** Not a 3D physics engine; high\-speed collisions/timestep and browser performance need checks\.
- **Tags:** general, Browser game physics
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/liabru/matter-js>) · [Source 2](<https://github.com/liabru/matter-js/blob/HEAD/README.md>) · [Source 3](<https://github.com/liabru/matter-js/blob/HEAD/LICENSE>)

### [Mitsuba 3](<https://github.com/mitsuba-renderer/mitsuba3>)

**What it is:** repo · local · Physically based research renderer with differentiable variants for controlled lighting/material reference tests\.

- **Setup:** Python/C\+\+ install and select CPU/GPU variant supported by hardware\.
- **Access and cost:** Free local library\.
- **License:** BSD\-3\-Clause\.
- **Suggested model effort:** High
- **Limits / check first:** Not a game runtime; inverse\-rendering data/lighting must be tested\.
- **Tags:** general, Rendering &amp; light transport
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/mitsuba-renderer/mitsuba3>) · [Source 2](<https://github.com/mitsuba-renderer/mitsuba3/blob/HEAD/README.md>) · [Source 3](<https://github.com/mitsuba-renderer/mitsuba3/blob/HEAD/LICENSE>)

### [motion\-skills](<https://github.com/iart-ai/motion-skills>)

**What it is:** repo · unknown · Workflow guidance for animated text, charts, explainers and WebGL motion\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Public repository metadata verified December 30, 2026
- **License:** MIT
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Choose only relevant modules and independently validate output\.
- **Tags:** general, Motion graphics and video
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/iart-ai/motion-skills>) · [Source 2](<https://x.com/renproton/status/2134008163154403406>)

### [Mud Wheels](<https://mud-wheels.mindblown.ai>)

**What it is:** site · unknown · Off\-road driving interface and scene reference\.

- **Setup:** Unknown — verify before use
- **Access and cost:** HTTP 200; title Mud Wheels
- **License:** Not an open\-source repository; see linked creator/product terms
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Not played or profiled; no source reuse rights verified\.
- **Tags:** general, Game examples and learning
- **Primary-source evidence (2026-12-30):** [Source 1](<https://mud-wheels.mindblown.ai>)

### [NixieFX runtime](<https://github.com/azakhary/nixie-fx>)

**What it is:** repo · local · Load visually\-authored deterministic particle effects into Three\.js or PixiJS\.

- **Setup:** Export effect bundle from editor and add runtime renderer adapter\.
- **Access and cost:** MIT runtime; editor access and pricing separate, not verified\.
- **License:** MIT
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** Editor terms and runtime license separate; check renderer compatibility\. Repository page verified; last maintenance date not independently established\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/azakhary/nixie-fx>) · [Source 2](<https://discourse.threejs.org/t/nixiefx-browser-particle-editor-with-an-open-source-three-js-runtime/93646>)

**Documented capabilities (missing = unknown):**

- Browser-based: **yes** · Browser runtime or web interface described by maintainers\. (2026-12-30) · [Evidence 1](<https://github.com/azakhary/nixie-fx>) · [Evidence 2](<https://discourse.threejs.org/t/nixiefx-browser-particle-editor-with-an-open-source-three-js-runtime/93646>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://discourse.threejs.org/t/nixiefx-browser-particle-editor-with-an-open-source-three-js-runtime/93646>)

### [Normal Maps for Sprite3D](<https://github.com/nerisal/normal-maps-for-sprite3d-plugin>)

**What it is:** repo · local · Support animated sprite lighting using aligned normal\-map frames in 3D\.

- **Setup:** Install Godot 4 plugin, author matching albedo/normal spritesheets\.
- **Access and cost:** Free local code under MIT; dependencies and assets may carry separate terms\.
- **License:** MIT
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** Forum reports material override problems; test your intended materials\. Last repository push 2026\-05\-04\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/nerisal/Normal-Maps-for-Sprite3D-Plugin>) · [Source 2](<https://forum.godotengine.org/t/3d-sprites-normal-mapping/79106>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://forum.godotengine.org/t/3d-sprites-normal-mapping/79106>)

### [onetake](<https://github.com/feitangyuan/onetake>)

**What it is:** repo · unknown · Design continuous\-camera product and feature sequences\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Public repository metadata verified December 30, 2026
- **License:** Noncommercial free; commercial product license offered \(per README\)
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Not blanket commercial open source; confirm rights before client work\.
- **Tags:** general, Motion graphics and video
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/feitangyuan/onetake>) · [Source 2](<https://x.com/0xpromptz/status/2133940464193507428>)

### [Open Image Denoise](<https://github.com/renderkit/oidn>)

**What it is:** repo · local · Denoise Monte\-Carlo rendered frames with optional normal/albedo guidance for faster clean draft footage\.

- **Setup:** Use platform release or integrated render engine; optional GPU/CPU device backends\.
- **Access and cost:** Free local library\.
- **License:** Apache\-2\.0\.
- **Suggested model effort:** High
- **Limits / check first:** Denoising can smudge detail or flicker on video; inspect motion, not a single still\. Inspect motion consistency; denoising may erase fine texture\.
- **Tags:** general, Rendering &amp; denoising, Rendering and denoising, Other AI resources
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/RenderKit/oidn>) · [Source 2](<https://github.com/RenderKit/oidn/blob/HEAD/README.md>) · [Source 3](<https://github.com/RenderKit/oidn/blob/HEAD/LICENSE.txt>) · [Source 4](<https://x.com/cryptowluha/status/2134960392505897367>)

### [OpenAssets](<https://github.com/open-era/openassets>)

**What it is:** repo · both · Search openly declared CC0 asset metadata and retrieve only needed assets with verifiable checksum\.

- **Setup:** Node22\+ optional local search after cloning; use current catalog at openvfx\.ai/assets/ and inspect individual records\.
- **Access and cost:** CC0 catalog as documented; verify each downloaded asset record; hosting/compute separate\.
- **License:** CC0\-1\.0
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** Offline catalog search does not download media; confirm individual provenance and rights before incorporating assets\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, dev\-community, successor\-project
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/open-era/OpenAssets>) · [Source 2](<https://github.com/open-era/OpenAssets/blob/HEAD/README.md>) · [Source 3](<https://github.com/open-era/OpenAssets/blob/HEAD/LICENSE.txt>) · [Source 4](<https://dev.to/antgamesai/opengames-stopping-ai-coding-agents-from-shipping-primitive-browser-game-slop-42jp>) · [Source 5](<https://raw.githubusercontent.com/open-era/OpenGames/HEAD/README.md>)

**Documented capabilities (missing = unknown):**

- Free hosted use: **yes** · Public free CC0 catalog (2026-12-30) · [Evidence 1](<https://github.com/open-era/OpenAssets/blob/HEAD/README.md>)
- Offline use: **yes** · Local catalog search only after cloning (2026-12-30) · [Evidence 1](<https://github.com/open-era/OpenAssets/blob/HEAD/README.md>)
- Browser-based: **yes** · Hosted asset search (2026-12-30) · [Evidence 1](<https://github.com/open-era/OpenAssets/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://dev.to/antgamesai/opengames-stopping-ai-coding-agents-from-shipping-primitive-browser-game-slop-42jp>)

### [OpenGame](<https://opengame.io>)

**What it is:** site · unknown · Discover playable browser games and creator resources, SDK and publishing documentation\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Primary public site loaded
- **License:** Not an open\-source repository; see linked creator/product terms
- **Suggested model effort:** Medium \(suggested reasoning effort; not benchmarked\)
- **Limits / check first:** Review platform submission and rights terms; do not assume all games can be reused\. Potential demo destination after a playable release\.
- **Tags:** general, Game publishing and discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://opengame.io>)

### [OpenVAT for Godot](<https://github.com/antzgames/openvat-for-godot>)

**What it is:** repo · local · Instance GPU\-driven animated crowds/objects using vertex animation textures\.

- **Setup:** Install Godot plug\-in; import OpenVAT geometry and configuration\.
- **Access and cost:** Free local code under MIT; dependencies and assets may carry separate terms\.
- **License:** MIT
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** Needs compatible VAT exporter; no arbitrary skeletal editing at runtime\. Last repository push 2026\-12\-11\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/antzGames/OpenVAT-for-Godot>) · [Source 2](<https://forum.godotengine.org/t/openvat-for-godot-animated-multimeshinstance3d-using-vertex-animation-textures/139440>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://forum.godotengine.org/t/openvat-for-godot-animated-multimeshinstance3d-using-vertex-animation-textures/139440>)

### [OpenVFX](<https://github.com/open-era/openvfx>)

**What it is:** repo · both · Find and adapt reusable browser visual effects for common 2D and 3D engines\.

- **Setup:** Review effect bundles or use npx openvfx find; verify engine compatibility and specific asset terms\.
- **Access and cost:** Zlib source; documented free online search/MCP without sign\-in\.
- **License:** Zlib
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** Effect quality and frame budget vary; license, preview, and runtime still need separate review\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, dev\-community, successor\-project
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/open-era/OpenVFX>) · [Source 2](<https://github.com/open-era/OpenVFX/blob/HEAD/README.md>) · [Source 3](<https://github.com/open-era/OpenVFX/blob/HEAD/LICENSE>) · [Source 4](<https://dev.to/antgamesai/opengames-stopping-ai-coding-agents-from-shipping-primitive-browser-game-slop-42jp>) · [Source 5](<https://raw.githubusercontent.com/open-era/OpenGames/HEAD/README.md>)

**Documented capabilities (missing = unknown):**

- Free hosted use: **yes** · Free hosted search/MCP without account (2026-12-30) · [Evidence 1](<https://github.com/open-era/OpenVFX/blob/HEAD/README.md>)
- Browser-based: **yes** · Public effect browser and browser\-engine bundles (2026-12-30) · [Evidence 1](<https://github.com/open-era/OpenVFX/blob/HEAD/README.md>)
- Codex workflow: **yes** · Codex integration documented (2026-12-30) · [Evidence 1](<https://github.com/open-era/OpenVFX/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://dev.to/antgamesai/opengames-stopping-ai-coding-agents-from-shipping-primitive-browser-game-slop-42jp>)

### [Razorline · Apex](<https://razorline.openai.chatgpt.site>)

**What it is:** site · unknown · Wingsuit\-flight demonstration useful for motion and spatial audio reference\.

- **Setup:** Unknown — verify before use
- **Access and cost:** HTTP 200; OpenAI sound article links to it
- **License:** Not an open\-source repository; see linked creator/product terms
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Inspect current game mechanics and sounds independently; no reuse rights assumed\.
- **Tags:** general, Game examples and learning
- **Primary-source evidence (2026-12-30):** [Source 1](<https://razorline.openai.chatgpt.site>)

### [React Three Fiber](<https://github.com/pmndrs/react-three-fiber>)

**What it is:** repo · local · React declarative scene composition around Three\.js, useful for interactive product visuals or lightweight worlds\.

- **Setup:** React, Three\.js and compatible fiber version\.
- **Access and cost:** Free local/browser\.
- **License:** MIT\.
- **Suggested model effort:** Medium
- **Limits / check first:** React abstraction doesn't solve draw calls or GPU memory; avoid excessive reactive updates\. Useful for React\-native web architecture, not compulsory for plain JS\.
- **Tags:** general, Browser game graphics, Rendering and effects
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/pmndrs/react-three-fiber>) · [Source 2](<https://github.com/pmndrs/react-three-fiber/blob/HEAD/readme.md>) · [Source 3](<https://github.com/pmndrs/react-three-fiber/blob/HEAD/LICENSE>) · [Source 4](<https://x.com/everyonebpup/status/2137120456121409974>)

### [Shader Skills](<https://github.com/gokayfem/shader-skills>)

**What it is:** repo · local · Task\-focused GLSL building blocks, examples, dependency bundler and checker for coding agents\.

- **Setup:** Node 22\.20\+ installer and Python check/render harness; WebGL2\.
- **Access and cost:** Free local kit; optional paid model eval mentioned in repo\.
- **License:** MIT shader library; bundled worlds retain their original MIT notices and credits\.
- **Suggested model effort:** High \(suggested reasoning effort; not benchmarked\)
- **Limits / check first:** Targets GLSL ES 3\.00/Shadertoy/WebGL2, not Unity HLSL; visual and GPU tests still necessary\. Benchmark the intended GPU and verify shader integration in the actual renderer\. Procedural water, terrain and lighting studies; narrow compatibility to WebGL2/GLSL ES\.
- **Tags:** general, Shader authoring &amp; agent skills, Shaders and graphics, Rendering and effects
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/gokayfem/shader-skills>) · [Source 2](<https://github.com/gokayfem/shader-skills/blob/HEAD/README.md>) · [Source 3](<https://github.com/gokayfem/shader-skills/blob/HEAD/LICENSE>) · [Source 4](<https://github.com/gokayfem/shader-skills/blob/HEAD/CREDITS.md>) · [Source 5](<https://x.com/anstapnever/status/2132463829544222974>)

### [shaders](<https://github.com/shader-effects-inc/shaders>)

**What it is:** repo · unknown · Reusable shader\-oriented creative effects and integration surface\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Public repository metadata verified December 30, 2026
- **License:** MIT
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Check individual asset credits and GPU budget\.
- **Tags:** general, Shaders and graphics
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/shader-effects-inc/shaders>) · [Source 2](<https://x.com/0xpromptz/status/2133940464193507428>)

### [Sherpa's Caravan](<https://store.steampowered.com/app/3927750/Sherpas_Caravan>)

**What it is:** site · unknown · Commercial game presentation and trailer reference for Himalayan settings\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Official Steam product page loaded
- **License:** Not an open\-source repository; see linked creator/product terms
- **Suggested model effort:** Medium \(suggested reasoning effort; not benchmarked\)
- **Limits / check first:** Do not reuse music, gameplay footage or game assets without permission\. Study trailer pacing and original game concepts only\.
- **Tags:** general, Game examples and learning, Playable development references
- **Primary-source evidence (2026-12-30):** [Source 1](<https://store.steampowered.com/app/3927750/Sherpas_Caravan>)

### [Sorpasso](<https://sorpasso.club>)

**What it is:** site · unknown · Driving reference with browser\-specific graphics and control modes\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Primary game page loaded
- **License:** Not an open\-source repository; see linked creator/product terms
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Current site notes Safari WebGPU limitations; test target devices\.
- **Tags:** general, Game examples and learning
- **Primary-source evidence (2026-12-30):** [Source 1](<https://sorpasso.club>)

### [Spark](<https://github.com/sparkjsdev/spark>)

**What it is:** repo · local · Three\.js Gaussian\-splat renderer for showing captured places with ordinary mesh scenes in web experiences\.

- **Setup:** Integrate compatible Three\.js and Spark; use supported splat asset\.
- **Access and cost:** Free local/browser library\.
- **License:** MIT\.
- **Suggested model effort:** High
- **Limits / check first:** Splats aren't conventional collisions, PBR surfaces or complete game geometry; benchmark memory and frame pacing\. Verify scene scale, sorting and hardware compatibility\.
- **Tags:** general, Browser 3D splat rendering, Shaders and graphics
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/sparkjsdev/spark>) · [Source 2](<https://github.com/sparkjsdev/spark/blob/HEAD/README.md>) · [Source 3](<https://github.com/sparkjsdev/spark/blob/HEAD/LICENSE>) · [Source 4](<https://x.com/renproton/status/2134008163154403406>)

### [Sport Master — Watershed](<https://sport-master.chirostudio.xyz>)

**What it is:** site · unknown · Multi\-activity sports example for transitions, animation and camera staging\.

- **Setup:** Unknown — verify before use
- **Access and cost:** HTTP 200; primary title confirmed
- **License:** Not an open\-source repository; see linked creator/product terms
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Not played or profiled; no source reuse rights verified\.
- **Tags:** general, Game examples and learning
- **Primary-source evidence (2026-12-30):** [Source 1](<https://sport-master.chirostudio.xyz>)

### [STRADA — Passo Sera](<https://vibegamer.io/game/strada-passo-sera>)

**What it is:** site · unknown · A public driving\-game listing useful for comparing presentation styles\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Directory page loaded; not a primary repo
- **License:** Not an open\-source repository; see linked creator/product terms
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** No playable test or source/asset reuse rights verified\.
- **Tags:** general, Game examples and learning
- **Primary-source evidence (2026-12-30):** [Source 1](<https://vibegamer.io/game/strada-passo-sera>)

### [SwiftShader](<https://github.com/google/swiftshader>)

**What it is:** repo · local · CPU software Vulkan implementation for graphics CI and deterministic\-ish render fallback experiments\.

- **Setup:** Build or use supported prebuilt integration; configure software backend\.
- **Access and cost:** Free local library\.
- **License:** Apache\-2\.0\.
- **Suggested model effort:** High
- **Limits / check first:** Software rasterizer results do not represent real GPU speed, WebGPU parity or physical\-device performance\. Useful for correctness checks only; software rendering is not native GPU performance\.
- **Tags:** general, Graphics QA &amp; software rendering, Graphics testing, Testing &amp; performance
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/google/swiftshader>) · [Source 2](<https://github.com/google/swiftshader/blob/HEAD/README.md>) · [Source 3](<https://github.com/google/swiftshader/blob/HEAD/LICENSE.txt>) · [Source 4](<https://x.com/0xmovez/status/2134006314221416458>)

### [three\-mesh\-bvh](<https://github.com/gkjohnson/three-mesh-bvh>)

**What it is:** repo · local · Accelerate spatial ray queries against Three\.js triangle meshes\.

- **Setup:** Install npm package with compatible Three\.js version\.
- **Access and cost:** Local/browser; no paid service
- **License:** MIT
- **Suggested model effort:** Medium for routine setup; High for difficult integration or review\. Recommendation, not a benchmark\.
- **Limits / check first:** Dynamic meshes may need BVH rebuild or refit\. Profiling\-driven improvement for collision or picking\.
- **Tags:** games &amp; graphics, local, Games &amp; graphics, general, Rendering and effects
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/gkjohnson/three-mesh-bvh>) · [Source 2](<https://github.com/gkjohnson/three-mesh-bvh/blob/master/README.md>) · [Source 3](<https://github.com/gkjohnson/three-mesh-bvh/blob/master/LICENSE>) · [Source 4](<https://x.com/everyonebpup/status/2137120456121409974>)

### [Three\.js](<https://github.com/mrdoob/three.js>)

**What it is:** repo · local · Browser 3D rendering, glTF integration, animation, physically based materials and WebGL/WebGPU\.

- **Setup:** Node/npm or ES module; test real graphics backends\.
- **Access and cost:** Free local/browser; optional hosting cost\.
- **License:** MIT\.
- **Suggested model effort:** High \(suggested reasoning effort; not benchmarked\)
- **Limits / check first:** Not a complete game engine or physics system; performance depends on scene/device\. Foundation for browser scenes, shaders, cameras and loaders\.
- **Tags:** general, Browser game graphics, Rendering and effects
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/mrdoob/three.js>) · [Source 2](<https://github.com/mrdoob/three.js/blob/HEAD/README.md>) · [Source 3](<https://github.com/mrdoob/three.js/blob/HEAD/LICENSE>) · [Source 4](<https://x.com/everyonebpup/status/2137120456121409974>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · MIT library can be built locally; optional deployment separate\. (2026-12-30) · [Evidence 1](<https://github.com/mrdoob/three.js/blob/HEAD/README.md>)
- Browser-based: **yes** · Cross\-browser WebGL/WebGPU 3D library\. (2026-12-30) · [Evidence 1](<https://github.com/mrdoob/three.js/blob/HEAD/README.md>)

### [Three\.js Grassworks](<https://grassworks.techredux.co>)

**What it is:** site · unknown · WebGPU grass system featuring terrain\-aware placement, LOD and wind\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Official product page; advertises US$100 single purchase
- **License:** Not an open\-source repository; see linked creator/product terms
- **Suggested model effort:** High \(suggested reasoning effort; not benchmarked\)
- **Limits / check first:** Commercial software license; not open source\. Benchmark a small scene before buying\. Reference terrain vegetation techniques, only buy if benchmark justifies it\.
- **Tags:** general, Shaders and graphics, World and terrain authoring, Mapping &amp; spatial
- **Primary-source evidence (2026-12-30):** [Source 1](<https://grassworks.techredux.co>)

### [Tiled](<https://github.com/mapeditor/tiled>)

**What it is:** repo · local · Editable tile maps, object layers and metadata for 2D scenes and game level pipelines\.

- **Setup:** Use editor and exported TMX/JSON; integrate renderer\.
- **Access and cost:** Free source/local builds; optional paid storefront support\.
- **License:** GPL editor/plugins; bundled libtiled and selected utilities BSD\-2\-Clause/BSD\-3\-Clause per COPYING\.
- **Suggested model effort:** Medium
- **Limits / check first:** Tilemaps do not solve game collision or camera logic; validate coordinate scales\.
- **Tags:** general, 2D level design
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/mapeditor/tiled>) · [Source 2](<https://github.com/mapeditor/tiled/blob/HEAD/README.md>) · [Source 3](<https://github.com/mapeditor/tiled/blob/HEAD/COPYING>)

### [Unity SDF UI Toolkit](<https://github.com/tlabaltoh/unity-sdf-ui-toolkit>)

**What it is:** repo · local · Draw scalable UI shapes, outlines and shadows via signed distance fields\.

- **Setup:** Install Unity package; use uGUI components\.
- **Access and cost:** Free local code under MIT; dependencies and assets may carry separate terms\.
- **License:** MIT
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** Full\-rectangle geometry can cause overdraw; test UI batching\. Repository page verified; last maintenance date not independently established\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/TLabAltoh/Unity-SDF-UI-Toolkit>) · [Source 2](<https://discussions.unity.com/t/unity-sdf-ui-toolkit-sdf-based-vector-ui-package/1584234>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://discussions.unity.com/t/unity-sdf-ui-toolkit-sdf-based-vector-ui-package/1584234>)

### [Unity Shader Globals](<https://github.com/fredmoreau/com.unity.shader-globals>)

**What it is:** repo · local · Centralize shader parameter editing across shared weather or effects materials\.

- **Setup:** Install Unity package; configure project settings\.
- **Access and cost:** Free local code under Unlicense; dependencies and assets may carry separate terms\.
- **License:** Unlicense
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** Unity\-only; global values can affect unrelated materials\. Repository page verified; last maintenance date not independently established\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/FredMoreau/com.unity.shader-globals>) · [Source 2](<https://discussions.unity.com/t/global-properties-for-vfx-graph/1542716>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://discussions.unity.com/t/global-properties-for-vfx-graph/1542716>)

### [Unity Trackpad Navigation](<https://github.com/kyubuns/unitytrackpadnavigation>)

**What it is:** repo · local · Use native\-feeling pan, pinch and orbit across Unity editor windows\.

- **Setup:** Apple Silicon Mac; add Git package URL via Unity Package Manager\.
- **Access and cost:** Free local code under MIT; dependencies and assets may carry separate terms\.
- **License:** MIT
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** Editor only; not a game runtime feature; tested Unity 6000\.3\. Last repository push 2026\-10\-09\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/kyubuns/UnityTrackpadNavigation>) · [Source 2](<https://discussions.unity.com/t/navigate-unity-with-your-mac-trackpad-pinch-pan-orbit-trackpad-navigation/1737671>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · Maintainer explicitly documents macOS Apple Silicon only\. (2026-12-30) · [Evidence 1](<https://github.com/kyubuns/UnityTrackpadNavigation>) · [Evidence 2](<https://discussions.unity.com/t/navigate-unity-with-your-mac-trackpad-pinch-pan-orbit-trackpad-navigation/1737671>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://discussions.unity.com/t/navigate-unity-with-your-mac-trackpad-pinch-pan-orbit-trackpad-navigation/1737671>)

### [VAT3 WGSL TypeScript](<https://github.com/floating-world-lda/vat3-wgsl-ts>)

**What it is:** repo · local · Replay Houdini vertex animation texture simulations in compatible browser graphics pipelines\.

- **Setup:** Export Houdini VAT3 assets; integrate WGSL and TypeScript examples\.
- **Access and cost:** Free local code under MIT; dependencies and assets may carry separate terms\.
- **License:** MIT
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** Houdini licensing separate; changing\-topology fluids have limitations\. Last repository push 2026\-11\-26\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/floating-world-lda/vat3-wgsl-ts>) · [Source 2](<https://discourse.threejs.org/t/houdini-vertex-animation-textures-vat-3-0-for-wgsl/92245>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://discourse.threejs.org/t/houdini-vertex-animation-textures-vat-3-0-for-wgsl/92245>)

### [VFX Graph Clocked and Loaded](<https://github.com/orsonfavrel/vfxgraph-clockedandloaded>)

**What it is:** repo · local · Study grass particles and graphics\-effect authoring in Unity VFX Graph\.

- **Setup:** Open documented Unity sample project\.
- **Access and cost:** Free local code under CC0\-1\.0; dependencies and assets may carry separate terms\.
- **License:** CC0\-1\.0
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** Reference project, not general terrain system; version dependencies\. Repository page verified; last maintenance date not independently established\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/OrsonFavrel/VFXGraph-ClockedAndLoaded>) · [Source 2](<https://discussions.unity.com/t/vfx-grass-with-vfx-graph-unity-livestream/1706554>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://discussions.unity.com/t/vfx-grass-with-vfx-graph-unity-livestream/1706554>)

### [VG](<https://github.com/kaiyao-ge/vg-api>)

**What it is:** repo · local · Explore a parallel CPU/GPU programming language that handles selected transfers and synchronization\.

- **Setup:** Use documented release on Linux/Windows or build on macOS26\+ Apple silicon; Vulkan1\.3 for examples\.
- **Access and cost:** MIT source; compatible GPU/driver required\.
- **License:** MIT
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** Experimental compiler/runtime; no demonstrated performance advantage for a real game\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, hacker\-news
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/Kaiyao-Ge/vg-api>) · [Source 2](<https://github.com/Kaiyao-Ge/vg-api/blob/HEAD/README.md>) · [Source 3](<https://github.com/Kaiyao-Ge/vg-api/blob/HEAD/LICENSE>) · [Source 4](<https://news.ycombinator.com/item?id=51113247>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · Apple silicon macOS26 build documented (2026-12-30) · [Evidence 1](<https://github.com/Kaiyao-Ge/vg-api/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://news.ycombinator.com/item?id=51113247>)

### [video\-talkcraft](<https://github.com/vincentwei1021/video-talkcraft>)

**What it is:** repo · unknown · Build voice\-led explanatory animation with timed visual scenes in Remotion\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Public repository metadata verified December 30, 2026
- **License:** License file present; terms not verified
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Use owned or authorized dialogue and check word timing\.
- **Tags:** general, Motion graphics and video
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/Vincentwei1021/video-talkcraft>) · [Source 2](<https://x.com/0xpromptz/status/2133940464193507428>)

### [wgpu](<https://github.com/gfx-rs/wgpu>)

**What it is:** repo · local · Rust cross\-platform graphics abstraction based on WebGPU, useful for custom renderers and shader validation experiments\.

- **Setup:** Cargo, supported native graphics backend or WebAssembly setup\.
- **Access and cost:** Free local library/browser target\.
- **License:** MIT or Apache\-2\.0 dual license\.
- **Suggested model effort:** High
- **Limits / check first:** Graphics feature limits differ by device; benchmark actual hardware\.
- **Tags:** general, Graphics API &amp; engine
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/gfx-rs/wgpu>) · [Source 2](<https://github.com/gfx-rs/wgpu/blob/HEAD/README.md>)

## Image generation &amp; design

### [apple\-design\-skill](<https://github.com/dickwu/apple-design-skill>)

**What it is:** repo · unknown · Review cross\-platform interfaces against Apple's human\-interface principles\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Public repository metadata verified December 30, 2026
- **License:** MIT
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Use for usability checks; do not copy proprietary Apple artwork\.
- **Tags:** general, UI and product design
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/dickwu/apple-design-skill>) · [Source 2](<https://x.com/0xpromptz/status/2133940464193507428>)

### [ComfyUI](<https://github.com/comfy-org/comfyui>)

**What it is:** repo · local · Graph\-based production workflows with reproducible seeds, conditioning, image/video/audio and texture steps\.

- **Setup:** Desktop installer or Python, download compatible model weights\.
- **Access and cost:** Free local; cloud/API nodes optional paid\.
- **License:** GPL\-3\.0 code; models/custom nodes have independent licenses\.
- **Suggested model effort:** High \(suggested reasoning effort; not benchmarked\)
- **Limits / check first:** Local hardware and model size set limits; only install trusted nodes\. Optional image/asset drafts; review model licenses and GPU needs\.
- **Tags:** general, Image &amp; multimodal creation, Generative visual assets
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/Comfy-Org/ComfyUI>) · [Source 2](<https://github.com/Comfy-Org/ComfyUI/blob/HEAD/README.md>) · [Source 3](<https://github.com/Comfy-Org/ComfyUI/blob/HEAD/LICENSE>) · [Source 4](<https://x.com/everyonebpup/status/2137120456121409974>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · Local graph runner; models and optional cloud/API services have separate terms\. (2026-12-30) · [Evidence 1](<https://github.com/Comfy-Org/ComfyUI/blob/HEAD/README.md>)
- Offline use: **yes** · Core explicitly supports offline mode; optional API nodes excluded\. (2026-12-30) · [Evidence 1](<https://github.com/Comfy-Org/ComfyUI/blob/HEAD/README.md>)
- Mac compatibility: **yes** · Desktop/local installation documented on macOS\. (2026-12-30) · [Evidence 1](<https://github.com/Comfy-Org/ComfyUI/blob/HEAD/README.md>)

### [Depth Anything V2](<https://github.com/depthanything/depth-anything-v2>)

**What it is:** repo · unknown · Estimate relative depth from single images to prototype parallax, compositing masks and 3D reference structure\.

- **Setup:** Python/PyTorch, choose exact model weights\.
- **Access and cost:** Free downloadable when model terms permit; GPU optional/practical\.
- **License:** Small model Apache\-2\.0; larger Base/Large/Giant variants CC\-BY\-NC\-4\.0 per repo\.
- **Suggested model effort:** High
- **Limits / check first:** Monocular depth is inferred, not surveyed geometry; noncommercial restrictions for larger weights\.
- **Tags:** general, Image depth estimation
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/DepthAnything/Depth-Anything-V2>) · [Source 2](<https://github.com/DepthAnything/Depth-Anything-V2/blob/HEAD/README.md>) · [Source 3](<https://github.com/DepthAnything/Depth-Anything-V2/blob/HEAD/LICENSE>)

### [DiffSynth\-Studio](<https://github.com/modelscope/diffsynth-studio>)

**What it is:** repo · local · Research and reusable training/inference scripts for image/video diffusion, including layer\-control/matting experiments\.

- **Setup:** Python/PyTorch environment, select supported pipeline and checkpoint; download only required models\.
- **Access and cost:** Free source; model licensing and GPU/cloud computation separate\.
- **License:** Apache\-2\.0\.
- **Suggested model effort:** High
- **Limits / check first:** Overlaps with general Diffusers workbench but provides specialized implementations; choose only if pipeline addresses measured work\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/modelscope/diffsynth-studio>) · [Source 2](<https://github.com/modelscope/DiffSynth-Studio>) · [Source 3](<https://github.com/modelscope/DiffSynth-Studio/blob/HEAD/README.md>) · [Source 4](<https://github.com/modelscope/DiffSynth-Studio/blob/HEAD/LICENSE>) · [Source 5](<https://huggingface.co/DiffSynth-Studio>) · [Source 6](<https://huggingface.co/blog/kelseye/qwen-image-layered-control>)

### [Diffusers](<https://github.com/huggingface/diffusers>)

**What it is:** repo · local · Python APIs for composable diffusion inference, schedulers, ControlNet and model\-specific generation pipelines\.

- **Setup:** Python, PyTorch, model weights; pick device and precision\.
- **Access and cost:** Free code/local inference; model hosting/cloud GPUs may cost\.
- **License:** Apache\-2\.0 library; each checkpoint separate\.
- **Suggested model effort:** High
- **Limits / check first:** Read model cards, use compatible versions; larger pipelines need VRAM\.
- **Tags:** general, Image &amp; multimodal creation
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/huggingface/diffusers>) · [Source 2](<https://github.com/huggingface/diffusers/blob/HEAD/README.md>) · [Source 3](<https://github.com/huggingface/diffusers/blob/HEAD/LICENSE>)

### [Diffusers\.js](<https://github.com/huggingface/diffusers.js>)

**What it is:** repo · local · Run image generation, editing, upscaling and supported video pipelines in\-browser with WebGPU, using Hub checkpoint formats directly\.

- **Setup:** Install npm package and serve over HTTPS or localhost; compatible WebGPU browser, weights and memory; agent guidance in AGENTS\.md\.
- **Access and cost:** Free source and local runtime; no API key/server necessary for ungated model paths; model terms, storage and hardware still apply\.
- **License:** Apache\-2\.0 code; all checkpoint licenses separate\.
- **Suggested model effort:** High
- **Limits / check first:** Initial weights download, device/WebGPU compatibility and memory limits; gated models may need access; generation fidelity untested here\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/huggingface/diffusers.js>) · [Source 2](<https://github.com/huggingface/diffusers.js/blob/HEAD/README.md>) · [Source 3](<https://github.com/huggingface/diffusers.js/blob/HEAD/LICENSE>) · [Source 4](<https://huggingface.co/blog/diffusersjs>) · [Source 5](<https://huggingface.co/spaces/webgpu-kernels/diffusers.js>) · [Source 6](<https://huggingface.co/blog/Monster-Code/diffusersjs-studio>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · Apache\-licensed runtime for ungated downloaded models; checkpoints have separate terms\. (2026-12-30) · [Evidence 1](<https://github.com/huggingface/diffusers.js/blob/HEAD/README.md>)
- Browser-based: **yes** · Runs local WebGPU pipelines in a supported browser over HTTPS or localhost\. (2026-12-30) · [Evidence 1](<https://github.com/huggingface/diffusers.js/blob/HEAD/README.md>)

### [FLUX\.1](<https://github.com/black-forest-labs/flux>)

**What it is:** repo · local · Reference open\-weight model inference for high\-detail images and structural/painting workflows\.

- **Setup:** Use supported weights via official code or Diffusers; GPU for practical inference\.
- **Access and cost:** Model\-specific access; local compute or optional hosted API costs\.
- **License:** Apache\-2\.0 code and FLUX\.1 schnell weights; dev\-family models non\-commercial licenses\.
- **Suggested model effort:** High
- **Limits / check first:** Don't equate code license with dev weights or unrestricted output rights; check exact model\.
- **Tags:** general, Image generation
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/black-forest-labs/flux>) · [Source 2](<https://github.com/black-forest-labs/flux/blob/HEAD/README.md>) · [Source 3](<https://github.com/black-forest-labs/flux/blob/HEAD/LICENSE>) · [Source 4](<https://github.com/black-forest-labs/flux/tree/main/model_licenses>)

### [G'MIC Studio](<https://github.com/greyclab/gmic-studio>)

**What it is:** repo · local · Run G'MIC image filters via a modern local web UI\.

- **Setup:** Install G'MIC and documented Python modules; launch local server\.
- **Access and cost:** Public code visible; commercial rights/cost not verified\.
- **License:** License not identified by primary repository metadata; verify explicit terms before reuse\.
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** New work in progress; filter coverage and UI may change\. Last repository push 2026\-12\-29\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/GreycLab/gmic-studio>) · [Source 2](<https://discuss.pixls.us/t/project-introducing-gmic-studio/63665>)

**Documented capabilities (missing = unknown):**

- Browser-based: **yes** · Browser runtime or web interface described by maintainers\. (2026-12-30) · [Evidence 1](<https://github.com/GreycLab/gmic-studio>) · [Evidence 2](<https://discuss.pixls.us/t/project-introducing-gmic-studio/63665>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://discuss.pixls.us/t/project-introducing-gmic-studio/63665>)

### [Impeccable](<https://github.com/pbakaus/impeccable>)

**What it is:** repo · local · Review generated frontend design using skills and source/rendered checks rather than aesthetics claims alone\.

- **Setup:** npx impeccable detect src/; optionally install reviewed skills and hooks\. Render checks use Chrome/Edge\.
- **Access and cost:** Apache code; local detector requires no LLM/API, agent usage separate\.
- **License:** Apache\-2\.0
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** Can flag design symptoms but not prove usability or brand quality; don't weaken browser security to satisfy checks\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, dev\-community
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/pbakaus/impeccable>) · [Source 2](<https://github.com/pbakaus/impeccable/blob/HEAD/README.md>) · [Source 3](<https://github.com/pbakaus/impeccable/blob/HEAD/LICENSE>) · [Source 4](<https://dev.to/nexonictech/fix-generic-ai-web-design-impeccable-for-coding-agents-15a2>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · Standalone detector needs no LLM/API (2026-12-30) · [Evidence 1](<https://github.com/pbakaus/impeccable/blob/HEAD/README.md>)
- Codex workflow: **yes** · Codex supported (2026-12-30) · [Evidence 1](<https://github.com/pbakaus/impeccable/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://dev.to/nexonictech/fix-generic-ai-web-design-impeccable-for-coding-agents-15a2>)

### [InvokeAI](<https://github.com/invoke-ai/invokeai>)

**What it is:** repo · local · Layered canvas, inpainting and node workflows for consistent scene art and design revisions\.

- **Setup:** Install launcher/manual; supports NVIDIA/AMD/Apple Silicon where documented\.
- **Access and cost:** Free local; hosted model providers billed separately\.
- **License:** Apache\-2\.0 core; model licenses vary\.
- **Suggested model effort:** High
- **Limits / check first:** Not all model families fit every GPU or allow commercial use\.
- **Tags:** general, Image &amp; multimodal creation
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/invoke-ai/InvokeAI>) · [Source 2](<https://github.com/invoke-ai/InvokeAI/blob/HEAD/README.md>) · [Source 3](<https://github.com/invoke-ai/InvokeAI/blob/HEAD/LICENSE>)

### [Konva](<https://github.com/konvajs/konva>)

**What it is:** repo · local · Interactive Canvas2D scene graph, transforms, drag and event handling for custom editors or annotation interfaces\.

- **Setup:** npm and compatible browser; optional React/Vue bindings\.
- **Access and cost:** Free local/browser library\.
- **License:** MIT\.
- **Suggested model effort:** Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\.
- **Limits / check first:** Canvas accessibility, high\-DPI and performance require intentional design\. README and repository identity checked; no installation, technical benchmark, or pricing verification performed\.
- **Tags:** general, 2D graphics &amp; editor UI, animation &amp; motion graphics, Animation &amp; motion graphics, 3D modeling &amp; animation
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/konvajs/konva>) · [Source 2](<https://github.com/konvajs/konva/blob/HEAD/README.md>) · [Source 3](<https://github.com/konvajs/konva/blob/HEAD/LICENSE>) · [Source 4](<https://github.com/konvajs/konva/blob/master/README.md>) · [Source 5](<https://github.com/konvajs/konva/blob/master/LICENSE>)

### [Krita Smart Select](<https://github.com/bmfreed/krita-smart-select>)

**What it is:** repo · local · Generate selection masks inside an artist\-defined lasso\.

- **Setup:** Install Krita plugin; initial model/runtime download required\.
- **Access and cost:** Free local code under GPL\-3\.0; dependencies and assets may carry separate terms\.
- **License:** GPL\-3\.0
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** Review hair, edges and model rights; local resource use varies\. Repository page verified; last maintenance date not independently established\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/BMFreed/krita-smart-select>) · [Source 2](<https://discuss.pixls.us/t/krita-smart-select-ai-powered-lasso-selection-plugin-for-soft-object-masks/58545>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://discuss.pixls.us/t/krita-smart-select-ai-powered-lasso-selection-plugin-for-soft-object-masks/58545>)

### [Pixelorama](<https://github.com/orama-interactive/pixelorama>)

**What it is:** repo · local · Pixel\-art editor for sprite frames, tile graphics and browser\-game texture assets\.

- **Setup:** Download platform package or run from Godot project\.
- **Access and cost:** Free local editor; optional storefront support\.
- **License:** MIT\.
- **Suggested model effort:** Low
- **Limits / check first:** 2D pixel styles, not photorealistic characters; consistent sprite dimensions and timing still needed\. README and repository identity checked; no installation, technical benchmark, or pricing verification performed\.
- **Tags:** general, 2D art &amp; sprite animation, animation &amp; motion graphics, Animation &amp; motion graphics, 3D modeling &amp; animation
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/Orama-Interactive/Pixelorama>) · [Source 2](<https://github.com/Orama-Interactive/Pixelorama/blob/HEAD/README.md>) · [Source 3](<https://github.com/Orama-Interactive/Pixelorama/blob/HEAD/LICENSE>) · [Source 4](<https://github.com/Orama-Interactive/Pixelorama/blob/master/README.md>) · [Source 5](<https://github.com/Orama-Interactive/Pixelorama/blob/master/LICENSE>)

### [Qwen\-Image / 2\.1](<https://github.com/qwenlm/qwen-image>)

**What it is:** repo · local · Text\-to\-image and editable visual asset workflow; 2\.1 model also supports transparent RGBA generation and layer edits\.

- **Setup:** Use model\-supported Diffusers version and exact checkpoint; test alpha/visual results and memory\.
- **Access and cost:** Free repository code; downloadable model access/usage subject to checkpoint\-specific terms and compute\.
- **License:** Apache\-2\.0 repository; Qwen\-Image\-2\.1 model uses separate Qwen Research License Agreement\.
- **Suggested model effort:** High
- **Limits / check first:** Not general unrestricted rights for 2\.1 weights; verify transparency and output permissions, not just visual appearance\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/qwenlm/qwen-image>) · [Source 2](<https://github.com/QwenLM/Qwen-Image>) · [Source 3](<https://github.com/QwenLM/Qwen-Image/blob/HEAD/README.md>) · [Source 4](<https://github.com/QwenLM/Qwen-Image/blob/HEAD/LICENSE>) · [Source 5](<https://huggingface.co/Qwen/Qwen-Image-2.1>)

### [Real\-ESRGAN](<https://github.com/xinntao/real-esrgan>)

**What it is:** repo · local · Image upscaling and restoration for thumbnails, textures and anime\-like assets\.

- **Setup:** Python or portable ncnn/Vulkan release; test platform build\.
- **Access and cost:** Free local; packaged Vulkan binaries offered\.
- **License:** BSD\-3\-Clause code; check model/release terms\.
- **Suggested model effort:** Medium
- **Limits / check first:** Hallucinated texture details aren't recovered reality\. Compare fine details on owned artwork; generated details are not factual evidence\.
- **Tags:** general, Image restoration, Video and media tooling, Video &amp; motion graphics
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/xinntao/Real-ESRGAN>) · [Source 2](<https://github.com/xinntao/Real-ESRGAN/blob/HEAD/README.md>) · [Source 3](<https://github.com/xinntao/Real-ESRGAN/blob/HEAD/LICENSE>) · [Source 4](<https://x.com/everyonebpup/status/2137120456121409974>)

### [SAM 2](<https://github.com/facebookresearch/sam2>)

**What it is:** repo · local · Promptable image masks and video object tracking for cutouts, rotoscoping and compositing\.

- **Setup:** Python/PyTorch, SAM 2\.1 checkpoints; optional CUDA extension\.
- **Access and cost:** Free local; GPU recommended\.
- **License:** Apache\-2\.0 code/checkpoints per repo\.
- **Suggested model effort:** High
- **Limits / check first:** Not a final compositor; validate masks, missed frames and occlusion\.
- **Tags:** general, Image &amp; video segmentation
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/facebookresearch/sam2>) · [Source 2](<https://github.com/facebookresearch/sam2/blob/HEAD/README.md>) · [Source 3](<https://github.com/facebookresearch/sam2/blob/HEAD/LICENSE>)

### [STAG](<https://github.com/divisio-ai/stag>)

**What it is:** repo · local · Tag batches of local photos and write searchable metadata sidecars\.

- **Setup:** Install GUI or CLI and download specified models\.
- **Access and cost:** Free local code under Apache\-2\.0; dependencies and assets may carry separate terms\.
- **License:** Apache\-2\.0
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** Review generated tags; preserve original sidecar metadata\. Last repository push 2025\-08\-19\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/DIVISIO-AI/stag>) · [Source 2](<https://discuss.pixls.us/t/stag-an-open-source-tool-for-automatic-image-tagging/48369>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://discuss.pixls.us/t/stag-an-open-source-tool-for-automatic-image-tagging/48369>)

### [SVG Scope Check](<https://github.com/itsdways/svg-scope-check>)

**What it is:** repo · local · Detect duplicate SVG fragment IDs and cross\-instance mask/gradient reference collisions in static markup\.

- **Setup:** Python 3\.10\+; run check on exported HTML; optional Chrome fixture smoke\.
- **Access and cost:** Free local MIT source\.
- **License:** MIT
- **Suggested model effort:** Suggested: Medium for static check; High for framework runtime debugging\.
- **Limits / check first:** Not an HTML sanitizer, runtime DOM check or universal SVG rewriting solution\.
- **Tags:** community, local, verified source, Design &amp; motion graphics
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/itsdways/svg-scope-check>)

## Language &amp; localization

### [nepal\-tts\-training](<https://github.com/ampixa/nepal-tts-training>)

**What it is:** repo · unknown · Investigate training resources for Nepali text\-to\-speech models\.

- **Setup:** Use linked training guide and obtain separately hosted datasets/weights\.
- **Access and cost:** Training experiments public; datasets/checkpoints not in repo; compute costs vary\.
- **License:** Not verified; public repository does not imply reuse permission
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Verify native\-speaker quality and rights; not a ready production voice\.
- **Tags:** nepali language, Nepali language
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/Ampixa/nepal-tts-training>) · [Source 2](<https://github.com/Ampixa/nepal-tts-training/blob/main/README.md>)

### [nepali\-tts](<https://github.com/byapaksigdel/nepali-tts>)

**What it is:** repo · local · Investigate a Nepali speech synthesis implementation\.

- **Setup:** Follow documented Piper VITS reproduction recipe; obtain datasets/checkpoints separately if available\.
- **Access and cost:** Public training code, offline target; datasets and checkpoints not committed; rights and compute separate\.
- **License:** Not verified; public repository does not imply reuse permission
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** No guarantee of deployable natural speech\.
- **Tags:** nepali language, Nepali language
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/ByapakSigdel/nepali-tts>) · [Source 2](<https://github.com/ByapakSigdel/nepali-tts/blob/main/README.md>)

### [nepali\-tts](<https://github.com/tamracar/nepali-tts>)

**What it is:** repo · unknown · Review Nepali text\-to\-speech code and documented models\.

- **Setup:** Check upstream environment, dependencies and weights\.
- **Access and cost:** Repository access; commercial rights and costs unknown
- **License:** Not verified; public repository does not imply reuse permission
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Run native\-speaker listening checks\.
- **Tags:** nepali language, Nepali language
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/tamracar/nepali-tts>) · [Source 2](<https://github.com/tamracar/nepali-tts/blob/main/README.md>)

### [sanoTTS](<https://github.com/ampixa/sanotts>)

**What it is:** repo · local · Generate small multilingual speech voices, including Nepali, for low\-resource hardware and browser applications\.

- **Setup:** Use sanotts Python package, web package or documented microcontroller build\.
- **Access and cost:** Local or browser; no hosted service required for documented modes\.
- **License:** GPL\-3\.0 \(see license for terms\)
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Review voice/model terms and listen with native speakers\. Small model is not a quality guarantee\. Check language quality and voice rights; benchmark actual hardware\.
- **Tags:** nepali language, local, hosted, Nepali language, general, Speech and audio, Audio, speech &amp; sound
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/Ampixa/sanoTTS>) · [Source 2](<https://github.com/Ampixa/sanoTTS/blob/master/README.md>) · [Source 3](<https://github.com/Ampixa/sanoTTS/blob/master/LICENSE>) · [Source 4](<https://x.com/heybackchannel/status/2097221330206949562>)

### [swar](<https://github.com/arjanchaudharyy/swar>)

**What it is:** repo · local · Generate Nepali, Nepali\-English mixed, or English speech in a model\-provided or consented reference voice\.

- **Setup:** Use documented playground for evaluation or download documented weights for local setup\.
- **Access and cost:** Playground listed as free to try; local model compute and weight terms separate\.
- **License:** MIT
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Only use voices with informed permission; native\-speaker intelligibility and commercial model rights require review\.
- **Tags:** nepali language, local, Nepali language
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/arjanchaudharyy/swar>) · [Source 2](<https://github.com/arjanchaudharyy/swar/blob/main/README.md>) · [Source 3](<https://github.com/arjanchaudharyy/swar/blob/main/LICENSE>)

## Mapping &amp; spatial

### [brush](<https://github.com/arthurbrussee/brush>)

**What it is:** repo · local · Explore Gaussian\-splat reconstruction in a portable GPU workflow\.

- **Setup:** Use supported binary/build per official README\.
- **Access and cost:** Local; GPU support varies
- **License:** Apache\-2\.0 per repository license\.
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Test on target hardware and capture data\. Support/speed depends on GPU and platform; splats require separate collision/asset authoring\. Verify GPU backend and output compatibility; splats are not collision meshes\.
- **Tags:** maps &amp; spatial, local, Maps &amp; spatial, general, 3D scene reconstruction, 3D modeling &amp; animation, 3D reconstruction
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/ArthurBrussee/brush>) · [Source 2](<https://github.com/ArthurBrussee/brush/blob/main/README.md>) · [Source 3](<https://github.com/ArthurBrussee/brush/blob/main/LICENSE>) · [Source 4](<https://github.com/ArthurBrussee/brush/blob/HEAD/README.md>) · [Source 5](<https://github.com/ArthurBrussee/brush/blob/HEAD/LICENSE>) · [Source 6](<https://x.com/cryptowluha/status/2134960392505897367>) · [Source 7](<https://x.com/gyome1_/status/2133629667999449572>)

### [cesium](<https://github.com/cesiumgs/cesium>)

**What it is:** repo · local · Render globe\-scale geospatial data in a browser\.

- **Setup:** Install CesiumJS; connect terrain/imagery source as needed\.
- **Access and cost:** Local renderer; some hosted data/services require account or cost
- **License:** Apache\-2\.0 engine\.
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Check geodata rights and provider quotas\. Imagery/elevation terms separate; a global viewer isn't a photoreal ground\-level game\.
- **Tags:** maps &amp; spatial, local, hosted, Maps &amp; spatial, general, Geospatial &amp; 3D worlds
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/CesiumGS/cesium>) · [Source 2](<https://github.com/CesiumGS/cesium/blob/main/README.md>) · [Source 3](<https://github.com/CesiumGS/cesium/blob/main/LICENSE.md>) · [Source 4](<https://github.com/CesiumGS/cesium/blob/HEAD/README.md>) · [Source 5](<https://github.com/CesiumGS/cesium/blob/HEAD/LICENSE.md>)

### [deck\.gl](<https://github.com/visgl/deck.gl>)

**What it is:** repo · local · Render large geospatial and tabular visualizations using GPU layers\.

- **Setup:** Install package; integrate with supported map renderer if needed\.
- **Access and cost:** Local/browser; data services separate
- **License:** MIT
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Measure GPU memory and interaction latency\.
- **Tags:** maps &amp; spatial, local, Maps &amp; spatial
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/visgl/deck.gl>) · [Source 2](<https://github.com/visgl/deck.gl/blob/master/README.md>) · [Source 3](<https://github.com/visgl/deck.gl/blob/master/LICENSE>)

### [gaussian\-splatting](<https://github.com/graphdeco-inria/gaussian-splatting>)

**What it is:** repo · unknown · Study original Gaussian\-splatting reconstruction pipeline\.

- **Setup:** Follow documented environments and scene data prerequisites\.
- **Access and cost:** Research code; GPU and license restrictions may apply
- **License:** Custom research/noncommercial license
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Upstream license permits noncommercial research/evaluation use; do not assume commercial\-game rights\. Verify data permission\.
- **Tags:** maps &amp; spatial, Maps &amp; spatial
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/graphdeco-inria/gaussian-splatting>) · [Source 2](<https://github.com/graphdeco-inria/gaussian-splatting/blob/main/README.md>) · [Source 3](<https://github.com/graphdeco-inria/gaussian-splatting/blob/main/LICENSE.md>)

### [map\-anything](<https://github.com/facebookresearch/map-anything>)

**What it is:** repo · unknown · Research multi\-view visual geometry reconstruction\.

- **Setup:** Follow upstream environment and pretrained weights documentation\.
- **Access and cost:** Research code; models and compute may have separate terms
- **License:** Apache\-2\.0
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Metrics and camera conditions matter; no survey\-grade claim\.
- **Tags:** maps &amp; spatial, Maps &amp; spatial
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/facebookresearch/map-anything>) · [Source 2](<https://github.com/facebookresearch/map-anything/blob/main/README.md>) · [Source 3](<https://github.com/facebookresearch/map-anything/blob/main/LICENSE>)

### [maplibre\-gl\-js](<https://github.com/maplibre/maplibre-gl-js>)

**What it is:** repo · local · Display interactive GPU\-accelerated vector maps\.

- **Setup:** Install JS package and configure a style and tile source\.
- **Access and cost:** Local/browser; tile sources may cost
- **License:** BSD\-3\-Clause
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** The renderer does not provide unlimited map data\.
- **Tags:** maps &amp; spatial, local, Maps &amp; spatial
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/maplibre/maplibre-gl-js>) · [Source 2](<https://github.com/maplibre/maplibre-gl-js/blob/main/README.md>) · [Source 3](<https://github.com/maplibre/maplibre-gl-js/blob/main/LICENSE.txt>)

### [tangram](<https://github.com/tangrams/tangram>)

**What it is:** repo · local · Build vector maps with customizable rendering styles\.

- **Setup:** Use JavaScript engine and scene/tile sources\.
- **Access and cost:** Local/browser; external map data may cost
- **License:** MIT
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Check current maintenance status and browser support\.
- **Tags:** maps &amp; spatial, local, Maps &amp; spatial
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/tangrams/tangram>) · [Source 2](<https://github.com/tangrams/tangram/blob/master/README.md>) · [Source 3](<https://github.com/tangrams/tangram/blob/master/LICENSE>)

## Other AI resources

### [polyhavenassets](<https://github.com/poly-haven/polyhavenassets>)

**What it is:** repo · unknown · Bring Poly Haven assets into Blender's asset browser\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Public repository metadata verified December 30, 2026
- **License:** GPL\-3\.0 \(add\-on\)
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Asset rights and plugin code are separate; inspect service requirements\.
- **Tags:** general, Asset creation and discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/Poly-Haven/polyhavenassets>) · [Source 2](<https://x.com/0xmovez/status/2134006314221416458>) · [Source 3](<https://x.com/gyome1_/status/2133629667999449572>)

### [Quixel Megascans on Fab](<https://www.fab.com/sellers/Quixel%20Megascans>)

**What it is:** site · unknown · Photogrammetry\-derived assets and materials for scene production\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Official seller page loaded; Fab EULA checked
- **License:** Not an open\-source repository; see linked creator/product terms
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Check actual item entitlement and EULA; no raw asset redistribution assumed\.
- **Tags:** general, Asset creation and discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://www.fab.com/sellers/Quixel%20Megascans>)

### [sam\-3d\-body](<https://github.com/facebookresearch/sam-3d-body>)

**What it is:** repo · unknown · Estimate human body representations for downstream reconstruction workflows\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Public repository metadata verified December 30, 2026
- **License:** License file present; model/weights terms must be checked
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Use consenting subjects and review geometry, privacy, and model restrictions\.
- **Tags:** general, Character and asset creation
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/facebookresearch/sam-3d-body>) · [Source 2](<https://x.com/cryptowluha/status/2134960392505897367>)

### [vite](<https://github.com/vitejs/vite>)

**What it is:** repo · unknown · Fast development server and production bundling for browser projects\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Public repository metadata verified December 30, 2026
- **License:** MIT
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Profile the final build rather than development mode\.
- **Tags:** general, Web development
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/vitejs/vite>) · [Source 2](<https://x.com/0xmovez/status/2134006314221416458>)

## Search &amp; knowledge

### [Anki](<https://github.com/ankitects/anki>)

**What it is:** repo · local · Open\-source desktop flashcard and spaced\-repetition engine; useful for retrieval practice with authorized content\.

- **Setup:** Install official build, create authorized flashcards and test scheduling behavior\.
- **Access and cost:** Desktop source license and other platform/sync commercial terms distinct; pricing unverified\.
- **License:** AGPL version 3 or later, with certain contributor portions under BSD 3\-Clause and other notices\.
- **Suggested model effort:** No model needed for repetition\. AI\-generated cards require human accuracy review\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Education and spaced repetition
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/ankitects/anki>) · [Source 2](<https://github.com/ankitects/anki/blob/main/LICENSE>)

### [AnythingLLM](<https://github.com/mintplex-labs/anything-llm>)

**What it is:** repo · unknown · Build document chat workspaces with local or remote inference\.

- **Setup:** Choose desktop or Docker and configure model/embedding provider\.
- **Access and cost:** Public repository; check model licenses, hosting/hardware and optional provider fees before use\.
- **License:** MIT
- **Suggested model effort:** High
- **Limits / check first:** README and unarchived public repository verified; no installation or independent runtime benchmark\. Community discussion is discovery evidence, not a product\-quality endorsement\.
- **Tags:** community\-discovery, reddit, public repository
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/mintplex-labs/anything-llm>) · [Source 2](<https://github.com/Mintplex-Labs/anything-llm>) · [Source 3](<https://github.com/Mintplex-Labs/anything-llm/blob/master/README.md>) · [Source 4](<https://github.com/Mintplex-Labs/anything-llm/blob/master/LICENSE>) · [Source 5](<https://www.reddit.com/r/LocalLLaMA/comments/1t7vp9v>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · README links desktop Mac download\. (2026-12-30) · [Evidence 1](<https://github.com/Mintplex-Labs/anything-llm/blob/master/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://www.reddit.com/r/LocalLLaMA/comments/1t7vp9v>)

### [CodeExplorer](<https://github.com/vmikhailov/code-explorer>)

**What it is:** repo · local · Build a local static graph of services, call sites and routes for navigation and agent context\.

- **Setup:** brew install vmikhailov/tap/ce; follow index/MCP instructions; optional VS Code integration\.
- **Access and cost:** MIT source; no hosted requirement documented\.
- **License:** MIT
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** Static analysis misses some dynamic runtime calls; check language coverage before relying on graph\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, hacker\-news
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/vmikhailov/code-explorer>) · [Source 2](<https://github.com/vmikhailov/code-explorer/blob/HEAD/README.md>) · [Source 3](<https://github.com/vmikhailov/code-explorer/blob/HEAD/LICENSE>) · [Source 4](<https://news.ycombinator.com/item?id=51008389>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · macOS Homebrew setup documented (2026-12-30) · [Evidence 1](<https://github.com/vmikhailov/code-explorer/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://news.ycombinator.com/item?id=51008389>)

### [fiche](<https://github.com/ameesme/fiche>)

**What it is:** repo · local · Import exported agent conversations into a searchable self\-hosted archive\.

- **Setup:** Docker Compose; access local browser at localhost:4747 and try a sanitized export first\.
- **Access and cost:** MIT source; own hosting costs separate\.
- **License:** MIT
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** Chat transcripts may contain secrets; limit network access and never expose an archive publicly by default\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, hacker\-news
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/ameesme/fiche>) · [Source 2](<https://github.com/ameesme/fiche/blob/HEAD/README.md>) · [Source 3](<https://github.com/ameesme/fiche/blob/HEAD/LICENSE>) · [Source 4](<https://news.ycombinator.com/item?id=51108949>)

**Documented capabilities (missing = unknown):**

- Browser-based: **yes** · Local browser interface (2026-12-30) · [Evidence 1](<https://github.com/ameesme/fiche/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://news.ycombinator.com/item?id=51108949>)

### [Gortex](<https://github.com/zzet/gortex>)

**What it is:** repo · local · Index code relationships across projects and worktrees so agents can retrieve precise source and dependencies\.

- **Setup:** Local index daemon with client integrations; inspect which folders are read and how updates are tracked\.
- **Access and cost:** Public source; local code indexing not necessarily model\-free across every mode\.
- **License:** Apache\-2\.0
- **Suggested model effort:** High
- **Limits / check first:** Index can go stale or miss language features; verify identified files directly, exclude secrets\. Default\-branch commit dated 2026\-12\-29\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/zzet/gortex>) · [Source 2](<https://github.com/zzet/gortex/blob/HEAD/README.md>) · [Source 3](<https://github.com/zzet/gortex/commit/b582ca9d85c513c6cb55cb2550a38cdfe8284db0>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · README explicitly identifies Codex support and macOS\. (2026-12-30) · [Evidence 1](<https://github.com/zzet/gortex/blob/HEAD/README.md>)
- Codex workflow: **yes** · README explicitly identifies Codex support and macOS\. (2026-12-30) · [Evidence 1](<https://github.com/zzet/gortex/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/jastfan/github-trending/blob/main/archives/2026-12/2026-12-28.md>)

### [GraphRAG](<https://github.com/microsoft/graphrag>)

**What it is:** repo · local · Build graph\-augmented document retrieval to handle questions needing relational context\.

- **Setup:** Python pipeline and compatible LLM/embedding provider; work from a small permitted dataset\.
- **Access and cost:** Public source; graph indexing and model calls can cost substantially\.
- **License:** MIT
- **Suggested model effort:** High
- **Limits / check first:** May be expensive and less useful for simple keyword retrieval; source claims still need verification\. Default\-branch commit dated 2026\-12\-14\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/microsoft/graphrag>) · [Source 2](<https://github.com/microsoft/graphrag/blob/HEAD/README.md>) · [Source 3](<https://github.com/microsoft/graphrag/commit/9f837908c0cac04e3673f52db5f64800ac1cadb9>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/jastfan/github-trending/blob/main/archives/2026-12/2026-12-27.md>)

### [Jade](<https://github.com/ianchitdas/jade>)

**What it is:** repo · local · Manage a local Markdown knowledge workspace with optional AI features\.

- **Setup:** Tauri prerequisites, clone, pnpm install \-\-frozen\-lockfile; use the documented dev build\.
- **Access and cost:** MIT source; optional model usage may cost\.
- **License:** MIT
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** Preview binaries may be unsigned; local editing is distinct from optional remote model requests\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, hacker\-news
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/ianchitdas/Jade>) · [Source 2](<https://github.com/ianchitdas/Jade/blob/HEAD/README.md>) · [Source 3](<https://github.com/ianchitdas/Jade/blob/HEAD/LICENSE>) · [Source 4](<https://news.ycombinator.com/item?id=51022099>)

**Documented capabilities (missing = unknown):**

- Offline use: **yes** · Core Markdown editing works offline (2026-12-30) · [Evidence 1](<https://github.com/ianchitdas/Jade/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://news.ycombinator.com/item?id=51022099>)

### [LlamaIndex](<https://github.com/run-llama/llama_index>)

**What it is:** repo · local · Framework for document ingestion, indexing, retrieval and model\-backed answer generation\.

- **Setup:** Install selected packages; use authorized documents and evaluate retrieval on actual questions\.
- **Access and cost:** Embedding/model calls, stores and optional hosted services billed separately\.
- **License:** MIT License
- **Suggested model effort:** Use only if full\-text or direct document retrieval is insufficient; keep source citations\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Search and retrieval
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/run-llama/llama_index>)

### [Local Rag](<https://github.com/jillesvangurp/local-rag>)

**What it is:** repo · local · Read and filter RSS/Atom feeds in a personal local browser workspace with optional AI\.

- **Setup:** Node24\.12\+; npm ci then npm start; documented desktop launchers and localhost UI\.
- **Access and cost:** MIT source; optional model usage separate\.
- **License:** MIT
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** Fetching feeds requires internet; local storage does not imply remote models work offline\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, hacker\-news
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/jillesvangurp/local-rag>) · [Source 2](<https://github.com/jillesvangurp/local-rag/blob/HEAD/README.md>) · [Source 3](<https://github.com/jillesvangurp/local-rag/blob/HEAD/LICENSE>) · [Source 4](<https://news.ycombinator.com/item?id=51048791>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · macOS launcher documented (2026-12-30) · [Evidence 1](<https://github.com/jillesvangurp/local-rag/blob/HEAD/README.md>)
- Browser-based: **yes** · Localhost browser UI (2026-12-30) · [Evidence 1](<https://github.com/jillesvangurp/local-rag/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://news.ycombinator.com/item?id=51048791>)

### [Meilisearch](<https://github.com/meilisearch/meilisearch>)

**What it is:** repo · both · Fast full\-text search with filters and typo tolerance for structured document indexes\.

- **Setup:** Run official server/container and build indexes with client SDK\.
- **Access and cost:** Hosting and optional cloud fees separate; pricing not verified\.
- **License:** MIT community code; Enterprise Edition portions are Business Source License 1\.1\.
- **Suggested model effort:** Try deterministic keyword indexing before AI\-powered retrieval\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Search and retrieval
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/meilisearch/meilisearch>) · [Source 2](<https://github.com/meilisearch/meilisearch/blob/main/LICENSE>)

### [Memvid](<https://github.com/memvid/memvid>)

**What it is:** repo · local · Package searchable persistent memory for agent workflows\.

- **Setup:** Follow repository SDK/CLI instructions and choose embedding method\.
- **Access and cost:** Public repository; check model licenses, hosting/hardware and optional provider fees before use\.
- **License:** Apache\-2\.0
- **Suggested model effort:** High
- **Limits / check first:** README and unarchived public repository verified; no installation or independent runtime benchmark\. Community discussion is discovery evidence, not a product\-quality endorsement\.
- **Tags:** community\-discovery, reddit, public repository
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/memvid/memvid>) · [Source 2](<https://github.com/memvid/memvid/blob/main/README.md>) · [Source 3](<https://github.com/memvid/memvid/blob/main/LICENSE>) · [Source 4](<https://www.reddit.com/r/LocalLLM/comments/1rn9yr1>)

**Documented capabilities (missing = unknown):**

- Offline use: **yes** · README explicitly says it works fully offline\. (2026-12-30) · [Evidence 1](<https://github.com/memvid/memvid/blob/main/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://www.reddit.com/r/LocalLLM/comments/1rn9yr1>)

### [Obsidian Vault Graph MCP](<https://github.com/rrocketter/obsidian-vault-graph>)

**What it is:** repo · local · Explore backlinks, link paths, missing notes and graph hubs through a local read\-only MCP plugin\.

- **Setup:** Enable desktop plugin and configure authorized MCP client using token\.
- **Access and cost:** Public repository; check third\-party model, app, provider and hardware costs separately\. No purchase or setup performed\.
- **License:** MIT
- **Suggested model effort:** High
- **Limits / check first:** Keyword search; desktop Obsidian must stay open; assistants may read private content even without write permissions\. Community announcement is discovery evidence; no independent runtime or security audit\.
- **Tags:** community\-discovery, obsidian\-forum
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/rrocketter/obsidian-vault-graph>) · [Source 2](<https://github.com/Rrocketter/obsidian-vault-graph>) · [Source 3](<https://github.com/Rrocketter/obsidian-vault-graph/blob/main/README.md>) · [Source 4](<https://github.com/Rrocketter/obsidian-vault-graph/blob/main/LICENSE>) · [Source 5](<https://forum.obsidian.md/t/vault-graph-mcp-let-claude-code-cursor-or-codex-read-the-link-graph-of-your-vault-local-read-only/122895>)

**Documented capabilities (missing = unknown):**

- Offline use: **yes** · README says local loopback endpoint with no outgoing network requests\. (2026-12-30) · [Evidence 1](<https://github.com/Rrocketter/obsidian-vault-graph/blob/main/README.md>)
- Mac compatibility: **yes** · README documents desktop macOS support; author reported testing Mac\. (2026-12-30) · [Evidence 1](<https://github.com/Rrocketter/obsidian-vault-graph/blob/main/README.md>)
- Codex workflow: **yes** · README explicitly documents Codex\. (2026-12-30) · [Evidence 1](<https://github.com/Rrocketter/obsidian-vault-graph/blob/main/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://forum.obsidian.md/t/vault-graph-mcp-let-claude-code-cursor-or-codex-read-the-link-graph-of-your-vault-local-read-only/122895>)

### [Onyx \(formerly Danswer\)](<https://github.com/onyx-dot-app/onyx>)

**What it is:** repo · unknown · Connect and search organizational information through a chat and search interface\.

- **Setup:** Deploy service and configure authorized connectors and model\.
- **Access and cost:** Public repository; check model licenses, hosting/hardware and optional provider fees before use\.
- **License:** Mixed MIT / enterprise license
- **Suggested model effort:** High
- **Limits / check first:** Enterprise modules have separate licensing; verify feature restrictions\. Community discussion is discovery evidence, not a product\-quality endorsement\.
- **Tags:** community\-discovery, reddit, public repository
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/onyx-dot-app/onyx>) · [Source 2](<https://github.com/onyx-dot-app/onyx/blob/main/README.md>) · [Source 3](<https://github.com/onyx-dot-app/onyx/blob/main/LICENSE>) · [Source 4](<https://www.reddit.com/r/LocalLLaMA/comments/1cm6u9f>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://www.reddit.com/r/LocalLLaMA/comments/1cm6u9f>)

### [OpenResearch](<https://github.com/alphaxiv/openresearch>)

**What it is:** repo · local · Add research\-oriented evidence gathering and references to a coding\-agent workflow\.

- **Setup:** Read its client\-specific setup and dependency documentation; external research sources may need network access\.
- **Access and cost:** Public source; underlying models and service usage separate\.
- **License:** MIT
- **Suggested model effort:** Medium
- **Limits / check first:** Citation links still need human/agent review; search breadth is not proof of correctness\. Default\-branch commit dated 2026\-12\-30\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/alphaxiv/openresearch>) · [Source 2](<https://github.com/alphaXiv/OpenResearch>) · [Source 3](<https://github.com/alphaXiv/OpenResearch/blob/HEAD/README.md>) · [Source 4](<https://github.com/alphaXiv/OpenResearch/commit/66a48da91d428d7e5783250bc47db1414e75d4b0>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · README explicitly lists macOS and Codex setup\. (2026-12-30) · [Evidence 1](<https://github.com/alphaXiv/OpenResearch/blob/HEAD/README.md>)
- Codex workflow: **yes** · README explicitly lists macOS and Codex setup\. (2026-12-30) · [Evidence 1](<https://github.com/alphaXiv/OpenResearch/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/jastfan/github-trending/blob/main/archives/2026-12/2026-12-26.md>)

### [Orlok](<https://github.com/rylos/orlok>)

**What it is:** repo · unknown · Organize self\-hosted notes and documents into linked searchable knowledge pages\.

- **Setup:** Deploy per docs; configure authorized document and model sources\.
- **Access and cost:** Public repository; check model licenses, hosting/hardware and optional provider fees before use\.
- **License:** AGPL\-3\.0
- **Suggested model effort:** High
- **Limits / check first:** README and unarchived public repository verified; no installation or independent runtime benchmark\. Community discussion is discovery evidence, not a product\-quality endorsement\.
- **Tags:** community\-discovery, reddit, public repository
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/rylos/orlok>) · [Source 2](<https://github.com/rylos/orlok/blob/main/README.md>) · [Source 3](<https://github.com/rylos/orlok/blob/main/LICENSE>) · [Source 4](<https://www.reddit.com/r/SelfHostedAI/comments/1xs31ux/orlok_a_selfhosted_ai_wiki_that_reads_your_notes>)

**Documented capabilities (missing = unknown):**

- Offline use: **yes** · README explicitly documents offline deployment with local models\. (2026-12-30) · [Evidence 1](<https://github.com/rylos/orlok/blob/main/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://www.reddit.com/r/SelfHostedAI/comments/1xs31ux/orlok_a_selfhosted_ai_wiki_that_reads_your_notes>)

### [Project Golem](<https://github.com/cybermagician/project_golem>)

**What it is:** repo · local · Visualize what document\-embedding retrieval activates during RAG queries\.

- **Setup:** Use documented Python dependencies and ingest demo data\.
- **Access and cost:** Public repository; check model licenses, hosting/hardware and optional provider fees before use\.
- **License:** Apache\-2\.0
- **Suggested model effort:** High
- **Limits / check first:** README and unarchived public repository verified; no installation or independent runtime benchmark\. Community discussion is discovery evidence, not a product\-quality endorsement\.
- **Tags:** community\-discovery, reddit, public repository
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/cybermagician/project_golem>) · [Source 2](<https://github.com/CyberMagician/Project_Golem>) · [Source 3](<https://github.com/CyberMagician/Project_Golem/blob/main/README.md>) · [Source 4](<https://github.com/CyberMagician/Project_Golem/blob/main/LICENSE>) · [Source 5](<https://www.reddit.com/r/LocalLLaMA/comments/1q998is>)

**Documented capabilities (missing = unknown):**

- Browser-based: **yes** · README specifies local browser UI\. (2026-12-30) · [Evidence 1](<https://github.com/CyberMagician/Project_Golem/blob/main/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://www.reddit.com/r/LocalLLaMA/comments/1q998is>)

### [QBank Preflight](<https://github.com/itsdways/qbank-preflight>)

**What it is:** repo · local · Find malformed question\-bank records, missing figures and duplicate IDs/stems before import\.

- **Setup:** Python; validate original JSON or supported Moodle XML\.
- **Access and cost:** Free local MIT source\.
- **License:** MIT
- **Suggested model effort:** Suggested: Medium for validation; High for content audit design\.
- **Limits / check first:** Structural checks do not validate answer explanations or facts\.
- **Tags:** community, local, verified source, Education &amp; knowledge
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/itsdways/qbank-preflight>)

### [Qdrant](<https://github.com/qdrant/qdrant>)

**What it is:** repo · both · Vector search database for similarity retrieval with metadata filtering\.

- **Setup:** Run official server/container, use SDK and embedding vectors\.
- **Access and cost:** Hosting, embedding model and optional cloud charges separate\.
- **License:** Apache License 2\.0
- **Suggested model effort:** Medium to implement retrieval evaluation; no large agent needed for nearest\-neighbor queries\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Search and retrieval
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/qdrant/qdrant>)

### [QMD](<https://github.com/tobi/qmd>)

**What it is:** repo · local · Index and search local project notes and documentation for grounded retrieval before changing code\.

- **Setup:** Local CLI with documented indexing and search modes, optional local model files\.
- **Access and cost:** Public source; optional embedding/reranking model download and hardware required\.
- **License:** MIT
- **Suggested model effort:** Medium
- **Limits / check first:** Search results can omit relevant evidence; inspect model/data and cache requirements\. Default\-branch commit dated 2026\-12\-18\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/tobi/qmd>) · [Source 2](<https://github.com/tobi/qmd/blob/HEAD/README.md>) · [Source 3](<https://github.com/tobi/qmd/commit/efce8a2f0e4a4e0a7de00757e1dd4c786691d779>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · README lists macOS Homebrew SQLite requirements; initial local model downloads may be required\. (2026-12-30) · [Evidence 1](<https://github.com/tobi/qmd/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/jastfan/github-trending/blob/main/archives/2026-12/2026-12-29.md>)

### [Quiz Figure Fairness](<https://github.com/itsdways/quiz-figure-fairness>)

**What it is:** repo · local · Spot missing alt text and potential answer giveaways in exported quiz figures\.

- **Setup:** Python; scan supported QTI archives locally\.
- **Access and cost:** Free local MIT source\.
- **License:** MIT
- **Suggested model effort:** Suggested: Medium; human review for ambiguous figures\.
- **Limits / check first:** Not an accessibility certification or content correctness review\.
- **Tags:** community, local, verified source, Education &amp; knowledge
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/itsdways/quiz-figure-fairness>)

### [RAGFlow](<https://github.com/infiniflow/ragflow>)

**What it is:** repo · unknown · Build document retrieval and grounded question\-answering pipelines\.

- **Setup:** Deploy documented stack and configure parsing/inference resources\.
- **Access and cost:** Public repository; check model licenses, hosting/hardware and optional provider fees before use\.
- **License:** Apache\-2\.0
- **Suggested model effort:** High
- **Limits / check first:** README and unarchived public repository verified; no installation or independent runtime benchmark\. Community discussion is discovery evidence, not a product\-quality endorsement\.
- **Tags:** community\-discovery, reddit, public repository
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/infiniflow/ragflow>) · [Source 2](<https://github.com/infiniflow/ragflow/blob/main/README.md>) · [Source 3](<https://github.com/infiniflow/ragflow/blob/main/LICENSE>) · [Source 4](<https://www.reddit.com/r/LocalLLaMA/comments/1cm6u9f>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://www.reddit.com/r/LocalLLaMA/comments/1cm6u9f>)

### [Recall Queue](<https://github.com/itsdways/recall-queue>)

**What it is:** repo · local · Schedule self\-authored recall cues with repeat intervals and atomic progress\.

- **Setup:** Python; use local JSON queue and documented CLI\.
- **Access and cost:** Free local MIT source\.
- **License:** MIT
- **Suggested model effort:** Suggested: Low/Medium for routine use; human authors validate study content\.
- **Limits / check first:** Not a sourced question bank or medical accuracy check\.
- **Tags:** community, local, verified source, Education &amp; knowledge
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/itsdways/recall-queue>)

### [sqlite\-vec](<https://github.com/asg017/sqlite-vec>)

**What it is:** repo · local · Add vector search to a SQLite\-based application without a standalone vector server\.

- **Setup:** Load SQLite extension using repository instructions\.
- **Access and cost:** Public repository; check model licenses, hosting/hardware and optional provider fees before use\.
- **License:** See repository license text
- **Suggested model effort:** High
- **Limits / check first:** README and unarchived public repository verified; no installation or independent runtime benchmark\. Community discussion is discovery evidence, not a product\-quality endorsement\.
- **Tags:** community\-discovery, reddit, public repository
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/asg017/sqlite-vec>) · [Source 2](<https://github.com/asg017/sqlite-vec/blob/main/README.md>) · [Source 3](<https://www.reddit.com/r/LocalLLaMA/comments/1wzn14o>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · README lists macOS among supported platforms\. (2026-12-30) · [Evidence 1](<https://github.com/asg017/sqlite-vec/blob/main/README.md>)
- Browser-based: **yes** · README explicitly lists browser WASM\. (2026-12-30) · [Evidence 1](<https://github.com/asg017/sqlite-vec/blob/main/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://www.reddit.com/r/LocalLLaMA/comments/1wzn14o>)

### [Synapse](<https://github.com/keutonim/synapse>)

**What it is:** repo · local · Expose a local, evidence\-oriented knowledge graph to agents through MCP\.

- **Setup:** Follow local dependency and data\-import setup\.
- **Access and cost:** Public repository; check model licenses, hosting/hardware and optional provider fees before use\.
- **License:** MIT
- **Suggested model effort:** High
- **Limits / check first:** README and unarchived public repository verified; no installation or independent runtime benchmark\. Community discussion is discovery evidence, not a product\-quality endorsement\.
- **Tags:** community\-discovery, reddit, public repository
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/keutonim/synapse>) · [Source 2](<https://github.com/Keutonim/Synapse>) · [Source 3](<https://github.com/Keutonim/Synapse/blob/main/README.md>) · [Source 4](<https://github.com/Keutonim/Synapse/blob/main/LICENSE>) · [Source 5](<https://www.reddit.com/r/OpenSourceAI/comments/1yatwzh/i_built_a_local_knowledge_base_that_ai_agents_can>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://www.reddit.com/r/OpenSourceAI/comments/1yatwzh/i_built_a_local_knowledge_base_that_ai_agents_can>)

### [Vault Graph MCP Engine](<https://github.com/rrocketter/vault-graph-mcp>)

**What it is:** repo · local · Expose the Obsidian link graph to MCP clients without keeping the app open\.

- **Setup:** Configure npm package, vault location and optional local embeddings\.
- **Access and cost:** Public repository; check third\-party model, app, provider and hardware costs separately\. No purchase or setup performed\.
- **License:** MIT
- **Suggested model effort:** High
- **Limits / check first:** Separate standalone engine for headless use; constrain vault scope to non\-sensitive authorized notes\. Community announcement is discovery evidence; no independent runtime or security audit\.
- **Tags:** community\-discovery, obsidian\-forum
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/rrocketter/vault-graph-mcp>) · [Source 2](<https://github.com/Rrocketter/vault-graph-mcp>) · [Source 3](<https://github.com/Rrocketter/vault-graph-mcp/blob/main/README.md>) · [Source 4](<https://github.com/Rrocketter/vault-graph-mcp/blob/main/LICENSE>) · [Source 5](<https://forum.obsidian.md/t/vault-graph-mcp-let-claude-code-cursor-or-codex-read-the-link-graph-of-your-vault-local-read-only/122895>)

**Documented capabilities (missing = unknown):**

- Offline use: **yes** · README states only optional local Ollama requests; no embeddings mode makes no network calls after setup\. (2026-12-30) · [Evidence 1](<https://github.com/Rrocketter/vault-graph-mcp/blob/main/README.md>)
- Codex workflow: **yes** · README includes Codex MCP setup\. (2026-12-30) · [Evidence 1](<https://github.com/Rrocketter/vault-graph-mcp/blob/main/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://forum.obsidian.md/t/vault-graph-mcp-let-claude-code-cursor-or-codex-read-the-link-graph-of-your-vault-local-read-only/122895>)

## Testing &amp; performance

### [Agent Browser](<https://github.com/vercel-labs/agent-browser>)

**What it is:** repo · local · Browser automation CLI aimed at coding agents; inspect page state, run flows and verify UI\.

- **Setup:** Install official package and follow documented browser setup; keep sessions scoped\.
- **Access and cost:** Browser execution and coding\-model usage separate\.
- **License:** Apache License 2\.0
- **Suggested model effort:** Compare to already\-installed Playwright CLI; do not install both unless one fills measured gap\.
- **Limits / check first:** README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. Verify server permission scope and use least\-privilege credentials\.
- **Tags:** general, Developer testing and quality, coding &amp; agent workflows, Coding &amp; agent workflows, Coding agents &amp; skills
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/vercel-labs/agent-browser>) · [Source 2](<https://github.com/vercel-labs/agent-browser/blob/main/README.md>) · [Source 3](<https://github.com/vercel-labs/agent-browser/blob/main/LICENSE>)

### [Agent Lightning](<https://github.com/microsoft/agent-lightning>)

**What it is:** repo · local · Study training and optimization of existing agent workflows through recorded interactions\.

- **Setup:** Python/uv project with training configuration and compatible runtimes\.
- **Access and cost:** Public source; model training, deployment and compute may be expensive\.
- **License:** MIT
- **Suggested model effort:** High
- **Limits / check first:** Research tooling, not an automatic quality upgrade; confirm experiment design and provider support\. Default\-branch commit dated 2026\-12\-18\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/microsoft/agent-lightning>) · [Source 2](<https://github.com/microsoft/agent-lightning/blob/HEAD/README.md>) · [Source 3](<https://github.com/microsoft/agent-lightning/commit/3c7741de4d2e5cc67878c28ac2b1f9729bd2b739>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/jastfan/github-trending/blob/main/archives/2026-12/2026-12-27.md>)

### [agent\-scan](<https://github.com/snyk/agent-scan>)

**What it is:** repo · unknown · Inspect AI\-agent integrations and MCP configurations for risk\.

- **Setup:** Follow current documented installation and scan scope\.
- **Access and cost:** Tool code; optional services/terms may change
- **License:** Apache\-2\.0
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Scan results are advisory, not a security guarantee\.
- **Tags:** security &amp; reliability, Security &amp; reliability
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/snyk/agent-scan>) · [Source 2](<https://github.com/snyk/agent-scan/blob/main/README.md>) · [Source 3](<https://github.com/snyk/agent-scan/blob/main/LICENSE>)

### [Browser Use](<https://github.com/browser-use/browser-use>)

**What it is:** repo · local · Agent\-driven browser interaction for exploratory tasks; prefer deterministic Playwright tests for regression\.

- **Setup:** Install Python package; configure browser and model with scoped access\.
- **Access and cost:** Model/browser compute and hosted service prices separate; not verified\.
- **License:** MIT License
- **Suggested model effort:** Medium for bounded exploratory tasks; avoid broad autonomous account actions\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Developer testing and quality
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/browser-use/browser-use>)

### [Caliper](<https://github.com/edonadei/caliper>)

**What it is:** repo · local · Compare the same agent with and without a skill or MCP, including repeated\-run outcome and token costs\.

- **Setup:** Caliper CLI via Homebrew or npm, configured with actual agent harness and evaluation assertions\.
- **Access and cost:** Free evaluation tool; underlying agent and optional judge model calls may cost\.
- **License:** MIT
- **Suggested model effort:** High
- **Limits / check first:** Control model, task and environment; stochastic run differences require more than one repetition\. Default\-branch commit dated 2026\-12\-23\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/edonadei/caliper>) · [Source 2](<https://github.com/edonadei/caliper/blob/HEAD/README.md>) · [Source 3](<https://github.com/edonadei/caliper/commit/0faa52af2cc9d2d55f8b1730a9dc693b696de487>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · README documents Homebrew installation and named Codex harness\. (2026-12-30) · [Evidence 1](<https://github.com/edonadei/caliper/blob/HEAD/README.md>)
- Codex workflow: **yes** · README documents Homebrew installation and named Codex harness\. (2026-12-30) · [Evidence 1](<https://github.com/edonadei/caliper/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/enhansome/enhansome-evals>)

### [Claude Code Action](<https://github.com/anthropics/claude-code-action>)

**What it is:** repo · both · GitHub Actions integration for reviewable Claude Code assistance on issues/PRs\.

- **Setup:** Review official workflow and use scoped secrets in authorized repo; avoid untrusted inputs/action instructions\.
- **Access and cost:** GitHub Actions and model/API costs separate\.
- **License:** MIT License
- **Suggested model effort:** Medium for initial workflow; approve consequential commits/PRs and do not auto\-run trusted code on forks\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Developer testing and quality
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/anthropics/claude-code-action>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>)

### [Cloudflare Security Audit Skill](<https://github.com/cloudflare/security-audit-skill>)

**What it is:** repo · local · Structure defensive source\-code audits, evidence\-backed findings, triage, and remediation verification on systems you own\.

- **Setup:** Coding\-agent skill; inspect requirements and choose authorized repository scope\.
- **Access and cost:** Public skill source; agent and optional infrastructure costs separate\.
- **License:** MIT
- **Suggested model effort:** High
- **Limits / check first:** Not a compliance certification or proof of no vulnerabilities; verify each finding and only audit authorized systems\. Default\-branch commit dated 2026\-12\-17\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/cloudflare/security-audit-skill>) · [Source 2](<https://github.com/cloudflare/security-audit-skill/blob/HEAD/README.md>) · [Source 3](<https://github.com/cloudflare/security-audit-skill/commit/ff8913ca900023b4b50b7d0db54fb9c321d7d29f>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/jastfan/github-trending/blob/main/archives/2026-12/2026-12-29.md>)

### [Coder Eval](<https://github.com/uipath/coder_eval>)

**What it is:** repo · local · Evaluate whether coding agents discover the right skill or tool and meet deterministic and scored checks in controlled cases\.

- **Setup:** Sandboxed YAML test suites with repository's provider adapters; consult exact runner docs\.
- **Access and cost:** Free framework; real model runs and infrastructure can incur charges\.
- **License:** Apache\-2\.0
- **Suggested model effort:** High
- **Limits / check first:** Agent skill activation and benchmark grades are not a guarantee of production security or quality\. Default\-branch commit dated 2026\-12\-29\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/uipath/coder_eval>) · [Source 2](<https://github.com/UiPath/coder_eval>) · [Source 3](<https://github.com/UiPath/coder_eval/blob/HEAD/README.md>) · [Source 4](<https://github.com/UiPath/coder_eval/commit/09c56f257538d7078314cdf877076489eb39a012>)

**Documented capabilities (missing = unknown):**

- Codex workflow: **yes** · README lists Codex among supported coding agent evaluation adapters\. (2026-12-30) · [Evidence 1](<https://github.com/UiPath/coder_eval/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/enhansome/enhansome-evals>)

### [Codex Action](<https://github.com/openai/codex-action>)

**What it is:** repo · unknown · Use Codex in GitHub Actions for scoped review, checks or automated routine coding tasks\.

- **Setup:** Review official action and permissions; start with read\-only or test repo workflow and protected branch\.
- **Access and cost:** GitHub Actions and Codex/API usage separate\.
- **License:** Apache License 2\.0
- **Suggested model effort:** Medium for initial workflow; ordinary tests should remain deterministic\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Developer testing and quality
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/openai/codex-action>) · [Source 2](<https://github.com/openai/codex-action/blob/HEAD/README.md>)

**Documented capabilities (missing = unknown):**

- Codex workflow: **yes** · Official GitHub action integrates Codex CLI; API access and runner costs separate\. (2026-12-30) · [Evidence 1](<https://github.com/openai/codex-action/blob/HEAD/README.md>)

### [DeepEval](<https://github.com/confident-ai/deepeval>)

**What it is:** repo · local · Write reproducible evaluations for LLM outputs, retrieval and multi\-step agents with defined metrics\.

- **Setup:** Python package with local test suite and explicit evaluator/model configuration\.
- **Access and cost:** Free framework; judge model calls and optional cloud tools may cost\.
- **License:** Apache\-2\.0
- **Suggested model effort:** High
- **Limits / check first:** LLM judges can be biased or mistaken; use deterministic gates and human review too\. Default\-branch commit dated 2026\-12\-29\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/confident-ai/deepeval>) · [Source 2](<https://github.com/confident-ai/deepeval/blob/HEAD/README.md>) · [Source 3](<https://github.com/confident-ai/deepeval/commit/faddf9fdd909f3aa79c564ca24955739570ff8f1>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/jastfan/github-trending/blob/main/archives/2026-12/2026-12-24.md>)

### [E2E](<https://github.com/e2e-inc/e2e>)

**What it is:** repo · local · Build browser and application tests from exact locators or bounded natural\-language tasks, with reusable replay evidence\.

- **Setup:** Node test framework/CLI; configure target and choose deterministic checks when possible\.
- **Access and cost:** Free source framework; model\-backed exploration may need provider access\.
- **License:** Apache\-2\.0
- **Suggested model effort:** Medium
- **Limits / check first:** Recorded paths do not guarantee all app states; no unsupported claims about physical devices\. Review cache behavior\. Default\-branch commit dated 2026\-12\-30\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/e2e-inc/e2e>) · [Source 2](<https://github.com/e2e-inc/e2e/blob/HEAD/README.md>) · [Source 3](<https://github.com/e2e-inc/e2e/commit/1ee0db2f4d854ce7401e32cbc0849ef4be375d2e>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · README names Codex, documents no\-model/no\-key replay and states macOS desktop engine is experimental; model exploration costs separate\. (2026-12-30) · [Evidence 1](<https://github.com/e2e-inc/e2e/blob/HEAD/README.md>)
- Mac compatibility: **yes** · README names Codex, documents no\-model/no\-key replay and states macOS desktop engine is experimental; model exploration costs separate\. (2026-12-30) · [Evidence 1](<https://github.com/e2e-inc/e2e/blob/HEAD/README.md>)
- Codex workflow: **yes** · README names Codex, documents no\-model/no\-key replay and states macOS desktop engine is experimental; model exploration costs separate\. (2026-12-30) · [Evidence 1](<https://github.com/e2e-inc/e2e/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/jastfan/github-trending/blob/main/archives/2026-12/2026-12-24.md>)

### [EvalScope](<https://github.com/modelscope/evalscope>)

**What it is:** repo · both · Model evaluation and serving performance tests across supported tasks/backends, useful before choosing model or fine\-tuning strategy\.

- **Setup:** Python package/configured benchmark, dataset and compatible local or API model endpoint\.
- **Access and cost:** Free code; model inference providers and GPU compute may cost\.
- **License:** Apache\-2\.0\.
- **Suggested model effort:** Medium
- **Limits / check first:** Benchmark scores can vary with prompt, model revisions and judge; avoid claiming universal performance\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/modelscope/evalscope>) · [Source 2](<https://github.com/modelscope/evalscope/blob/HEAD/README.md>) · [Source 3](<https://github.com/modelscope/evalscope/blob/HEAD/LICENSE>) · [Source 4](<https://huggingface.co/blog/tastelikefeet/ms-swift-50-a-training-framework-for-speed-and-age>)

### [Evaluate](<https://github.com/huggingface/evaluate>)

**What it is:** repo · local · Reusable metrics and evaluation module loading for reproducible model/output comparisons on permitted datasets\.

- **Setup:** Python package, pin metric module and model/data versions; inspect exact metric configuration\.
- **Access and cost:** Free code/local metric execution; model/API\-based evaluations may cost\.
- **License:** Apache\-2\.0\.
- **Suggested model effort:** Medium
- **Limits / check first:** Select metrics to match user task; benchmark validity and human review remain necessary\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/huggingface/evaluate>) · [Source 2](<https://github.com/huggingface/evaluate/blob/HEAD/README.md>) · [Source 3](<https://github.com/huggingface/evaluate/blob/HEAD/LICENSE>) · [Source 4](<https://huggingface.co/docs/evaluate/main/index>)

### [FlowGuard](<https://github.com/liuyingxuvka/flowguard>)

**What it is:** repo · local · Write test\-time agreements about duplicated business rules, permitted writes, and errors that must not be silently swallowed\.

- **Setup:** Python package for pytest, or JavaScript/Vitest integration; configure specific evidence\-based contracts in a branch\.
- **Access and cost:** Free local guardrail; model calls only if a user chooses an external coding assistant\.
- **License:** MIT
- **Suggested model effort:** High
- **Limits / check first:** Only catches explicitly defined and exercised invariants; not a substitute for coverage or human review\. Default\-branch commit dated 2026\-12\-22\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/liuyingxuvka/flowguard>) · [Source 2](<https://github.com/liuyingxuvka/FlowGuard>) · [Source 3](<https://github.com/liuyingxuvka/FlowGuard/blob/HEAD/README.md>) · [Source 4](<https://github.com/liuyingxuvka/FlowGuard/commit/b00095befa4f32b7e27d2b5f31883bc88db6d344>)

**Documented capabilities (missing = unknown):**

- Codex workflow: **yes** · README names Codex among supported assistants and provides local pytest/Vitest examples; offline guarantee not evaluated\. (2026-12-30) · [Evidence 1](<https://github.com/liuyingxuvka/FlowGuard/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/openai/codex/discussions/65856>)

### [FrameStall](<https://github.com/itsdways/framestall>)

**What it is:** repo · local · Measure long frames, frame pacing and first\-use stalls instead of relying on average FPS\.

- **Setup:** Serve the cloned repo with python3 \-m http\.server 8000 and open localhost:8000; no npm install\. Add frame\-stall\.mjs to the game\. Node\.js 20\+ runs comparison CLI and tests\.
- **Access and cost:** Free local MIT source; own hardware\.
- **License:** MIT
- **Suggested model effort:** Suggested: Medium for harness; High for interpreting GPU/CPU bottlenecks\.
- **Limits / check first:** Timings are not GPU or paint attribution; use browser profilers too\.
- **Tags:** community, local, verified source
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/itsdways/framestall>) · [Source 2](<https://github.com/itsdways/framestall#readme>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · MIT\-licensed dependency\-free browser recorder and local Node comparison scripts\. (2026-12-30) · [Evidence 1](<https://github.com/itsdways/framestall#readme>)
- Offline use: **yes** · The demo serves the repository from localhost; recordings and comparisons stay on the machine without telemetry\. (2026-12-30) · [Evidence 1](<https://github.com/itsdways/framestall#readme>)
- Browser-based: **yes** · The documented local browser demo records frame intervals; integration runs in the actual game page\. (2026-12-30) · [Evidence 1](<https://github.com/itsdways/framestall#readme>)

### [Future AGI](<https://github.com/future-agi/future-agi>)

**What it is:** repo · both · Trace agent interactions and evaluate tool behaviors on controlled test examples\.

- **Setup:** Self\-host API/observability stack or Python/JS instrumentation with provider configuration\.
- **Access and cost:** Public source and self\-host options; hosted plans, evaluations and inference may cost\.
- **License:** Apache\-2\.0
- **Suggested model effort:** High
- **Limits / check first:** Trace data may contain secrets; evaluate with redacted fixtures and scoped retention\. Default\-branch commit dated 2026\-12\-28\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/future-agi/future-agi>) · [Source 2](<https://github.com/future-agi/future-agi/blob/HEAD/README.md>) · [Source 3](<https://github.com/future-agi/future-agi/commit/633abc4a8b67c2726ce24058ddf471e690d056af>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/jastfan/github-trending/blob/main/archives/2026-12/2026-12-27.md>)

### [Game Launch Check](<https://github.com/itsdways/game-launch-check>)

**What it is:** repo · local · Verify browser game loading, save/resume, animation playback, sound loops, renderer parity and 3D geometry persistence\.

- **Setup:** Node\.js, Playwright and Chromium; clone and follow README; use real target browser for device\-specific checks\.
- **Access and cost:** Free local MIT source; browser/test hardware\.
- **License:** MIT
- **Suggested model effort:** Suggested: Medium for running fixtures; High for rendering or persistence bugs\.
- **Limits / check first:** Fixtures are not certification of arbitrary games or physical device performance\.
- **Tags:** community, local, verified source
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/itsdways/game-launch-check>)

### [Gauge CLI](<https://github.com/gauge-sh/gauge-cli>)

**What it is:** repo · local · Evaluate SDKs, APIs, skills and onboarding with agents in clean containers rather than judging prompts by intuition\.

- **Setup:** Node22\.13\+, Docker; npm install \-g @withgauge/cli; preview a plan before executing with a supported agent\.
- **Access and cost:** MIT CLI; agent calls and container resources separate\.
- **License:** MIT
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** Linux Docker sandbox testing does not establish production usability; actual evaluation consumes model quota\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, hacker\-news
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/gauge-sh/gauge-cli>) · [Source 2](<https://github.com/gauge-sh/gauge-cli/blob/HEAD/README.md>) · [Source 3](<https://github.com/gauge-sh/gauge-cli/blob/HEAD/LICENSE>) · [Source 4](<https://news.ycombinator.com/item?id=50371090>)

**Documented capabilities (missing = unknown):**

- Codex workflow: **yes** · Supports signed\-in Codex (2026-12-30) · [Evidence 1](<https://github.com/gauge-sh/gauge-cli/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://news.ycombinator.com/item?id=50371090>)

### [Gitleaks](<https://github.com/gitleaks/gitleaks>)

**What it is:** repo · local · Detect candidate credentials/secrets in source files and Git history before sharing code\.

- **Setup:** Install official release/container and run on authorized repository\.
- **Access and cost:** No model/API cost required; CI costs separate\.
- **License:** MIT License
- **Suggested model effort:** No reasoning for scanning; verify false positives and rotate actual exposed secrets\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Developer testing and quality
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/gitleaks/gitleaks>)

### [Inspect AI](<https://github.com/ukgovernmentbeis/inspect_ai>)

**What it is:** repo · both · Evaluation harness for models and agents using tasks, solvers, scorers and structured logs; useful for safe isolated acceptance testing\.

- **Setup:** Python package, sandbox configuration where needed, supported model endpoint and test task\.
- **Access and cost:** Free code; model API and compute costs may apply\.
- **License:** MIT\.
- **Suggested model effort:** High
- **Limits / check first:** Do not execute third\-party submitted code beside live credentials; benchmark/scorer choices are not safety certification\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/ukgovernmentbeis/inspect_ai>) · [Source 2](<https://github.com/UKGovernmentBEIS/inspect_ai>) · [Source 3](<https://github.com/UKGovernmentBEIS/inspect_ai/blob/HEAD/README.md>) · [Source 4](<https://github.com/UKGovernmentBEIS/inspect_ai/blob/HEAD/LICENSE>) · [Source 5](<https://huggingface.co/docs/inference-providers/en/guides/evaluation-inspect-ai>) · [Source 6](<https://huggingface.co/blog/community-evals>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://huggingface.co/blog/community-evals>)

### [k6](<https://github.com/grafana/k6>)

**What it is:** repo · local · Scriptable load testing for web service latency and throughput, distinct from unit\-test results\.

- **Setup:** Install official binary/container; run authorized synthetic requests\.
- **Access and cost:** Optional cloud/CI/target hosting costs; pricing not verified\.
- **License:** GNU Affero General Public License v3\.0
- **Suggested model effort:** Medium to design a bounded representative load test; deterministic afterward\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Developer testing and quality
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/grafana/k6>)

### [Lighteval](<https://github.com/huggingface/lighteval>)

**What it is:** repo · both · Evaluation toolkit for model comparisons with sample\-level logs, local/served model support and custom tasks\.

- **Setup:** Python library and supported backend; pin test data, model and scorer; save per\-sample results\.
- **Access and cost:** Free code; local hardware or inference provider charges\.
- **License:** MIT\.
- **Suggested model effort:** High
- **Limits / check first:** Automated scores and judge models require task\-specific review; report prompt/revision/backend\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/huggingface/lighteval>) · [Source 2](<https://github.com/huggingface/lighteval/blob/HEAD/README.md>) · [Source 3](<https://github.com/huggingface/lighteval/blob/HEAD/LICENSE>) · [Source 4](<https://huggingface.co/docs/lighteval/index>) · [Source 5](<https://huggingface.co/docs/lighteval/inspect-ai>)

### [LLM Budget Guard](<https://github.com/chaladshop/llm-budget-guard>)

**What it is:** repo · local · Estimate request spending and keep an explicit local accounting trail for routed model calls\.

- **Setup:** Python3\.9\+; pip install \. from reviewed checkout, supply current pricing and optional endpoint configuration\.
- **Access and cost:** MIT core; local tracking, optional endpoints/services charge separately\.
- **License:** MIT
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** Only observed and correctly priced calls are counted; not a provider\-side hard spend cap\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, dev\-community
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/chaladshop/llm-budget-guard>) · [Source 2](<https://github.com/chaladshop/llm-budget-guard/blob/HEAD/README.md>) · [Source 3](<https://github.com/chaladshop/llm-budget-guard/blob/HEAD/LICENSE>) · [Source 4](<https://dev.to/chaladshop/i-built-6-local-first-mit-agent-skills-mcp-servers-in-pure-python-zero-saas-bloat-36eh>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · Free local accounting CLI (2026-12-30) · [Evidence 1](<https://github.com/chaladshop/llm-budget-guard/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://dev.to/chaladshop/i-built-6-local-first-mit-agent-skills-mcp-servers-in-pure-python-zero-saas-bloat-36eh>)

### [LM Evaluation Harness](<https://github.com/eleutherai/lm-evaluation-harness>)

**What it is:** repo · both · Run language\-model benchmarks against local models or supported remote APIs with controlled prompts and reproducible configs\.

- **Setup:** Python environment; choose model/backend/tasks and dataset revision; run small held\-out samples first\.
- **Access and cost:** Free code; GPUs, API calls and data access may cost\.
- **License:** MIT\.
- **Suggested model effort:** High
- **Limits / check first:** Leaderboard scores are not equivalent to task usefulness or medical accuracy; avoid training contamination and prompt cherry\-picking\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/eleutherai/lm-evaluation-harness>) · [Source 2](<https://github.com/EleutherAI/lm-evaluation-harness>) · [Source 3](<https://github.com/EleutherAI/lm-evaluation-harness/blob/HEAD/README.md>) · [Source 4](<https://github.com/EleutherAI/lm-evaluation-harness/blob/HEAD/LICENSE.md>) · [Source 5](<https://huggingface.co/docs/leaderboards/en/open_llm_leaderboard/about>) · [Source 6](<https://huggingface.co/blog/open-llm-leaderboard-mmlu>)

### [Math\-Verify](<https://github.com/huggingface/math-verify>)

**What it is:** repo · local · Parse and compare mathematical answers symbolically instead of naive string matching for suitable evaluation problems\.

- **Setup:** Python package and supported answer extraction; verify equivalence on your own examples\.
- **Access and cost:** Free local library\.
- **License:** Apache\-2\.0 per official repository metadata\.
- **Suggested model effort:** Medium
- **Limits / check first:** Equivalent parsed math is not proof of reasoning correctness; extraction/format corner cases remain\.
- **Tags:** Hugging Face ecosystem, AI production tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/huggingface/math-verify>) · [Source 2](<https://github.com/huggingface/Math-Verify>) · [Source 3](<https://github.com/huggingface/Math-Verify/blob/HEAD/README.md>) · [Source 4](<https://huggingface.co/blog/math_verify_leaderboard>)

### [OpenSync](<https://github.com/waynesutton/opensync>)

**What it is:** repo · unknown · Track coding\-agent session activity and token use, and export evaluation examples\.

- **Setup:** Inspect local sync plugin, choose self\-host or configured service\.
- **Access and cost:** Public repository; check third\-party model, app, provider and hardware costs separately\. No purchase or setup performed\.
- **License:** MIT
- **Suggested model effort:** High
- **Limits / check first:** Session contents may include private data; scrutinize upload filters and use a restricted test project\. Community announcement is discovery evidence; no independent runtime or security audit\.
- **Tags:** community\-discovery, openai\-community
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/waynesutton/opensync>) · [Source 2](<https://github.com/waynesutton/opensync/blob/main/README.md>) · [Source 3](<https://github.com/waynesutton/opensync/blob/main/LICENSE>) · [Source 4](<https://community.openai.com/t/codex-cli-dashboard-to-monitor-session-activity-token-spend-and-eval-export-open-source/1372449>)

**Documented capabilities (missing = unknown):**

- Codex workflow: **yes** · README lists Codex CLI sync plugin\. (2026-12-30) · [Evidence 1](<https://github.com/waynesutton/opensync/blob/main/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://community.openai.com/t/codex-cli-dashboard-to-monitor-session-activity-token-spend-and-eval-export-open-source/1372449>)

### [PatchProof](<https://github.com/jayadityavetsa/patchproof>)

**What it is:** repo · local · Check whether changed regression tests actually fail before and pass after the code fix\.

- **Setup:** Use npx @jayadityavetsa/patchproof check \-\-head HEAD in a reviewed test environment; pytest/Jest/Vitest support\.
- **Access and cost:** No model or account needed for local checker; Apache code\.
- **License:** Apache\-2\.0
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** Validates selected tests and revisions, not exhaustive behavior or security\. Audit CI changes separately\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, hacker\-news
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/JayadityaVetsa/PatchProof>) · [Source 2](<https://github.com/JayadityaVetsa/PatchProof/blob/HEAD/README.md>) · [Source 3](<https://github.com/JayadityaVetsa/PatchProof/blob/HEAD/LICENSE>) · [Source 4](<https://news.ycombinator.com/item?id=51044922>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · Local checker has no model or account required (2026-12-30) · [Evidence 1](<https://github.com/JayadityaVetsa/PatchProof/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://news.ycombinator.com/item?id=51044922>)

### [Phoenix](<https://github.com/arize-ai/phoenix>)

**What it is:** repo · both · Tracing and evaluation for model\-backed applications, including debugging tool calls and retrieval behavior\.

- **Setup:** Install official package/container on a controlled environment; review telemetry settings \(web usage analytics\) and avoid logging secrets\.
- **Access and cost:** Observer infrastructure and model\-evaluator/hosted costs separate\.
- **License:** Elastic License 2\.0 \(source available\) for server/platform; client and OpenInference packages use Apache\-2\.0\. Do not label entire platform permissive OSS\.
- **Suggested model effort:** Use only for an actual multi\-step model application; no benefit for simple deterministic utility\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Model evaluation and testing
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/Arize-ai/phoenix>) · [Source 2](<https://github.com/Arize-ai/phoenix/blob/main/LICENSE>)

### [Playwright](<https://github.com/microsoft/playwright>)

**What it is:** repo · local · Real browser automation, smoke testing and reproducible UI flows for browser games, apps and websites\.

- **Setup:** Install Playwright and its browser binaries or use a supported browser channel\.
- **Access and cost:** No model tokens to run tests; CI/browser compute costs separate\.
- **License:** Apache License 2\.0
- **Suggested model effort:** No reasoning for repeated tests; Medium to build first regression\.
- **Limits / check first:** Game start, stable\-camera visual checks and UI regression tests\.
- **Tags:** general, Developer testing and quality, Creative verification
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/microsoft/playwright>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>)

### [Playwright CLI](<https://github.com/microsoft/playwright-cli>)

**What it is:** repo · local · Concise shell\-based browser automation and skill workflows, suited to coding agents with many commands and limited context\.

- **Setup:** Use official Playwright CLI npm package and optional installable skills; test an owned local app\.
- **Access and cost:** No model required by the CLI itself; browser compute and agent calls separate\.
- **License:** Apache License 2\.0
- **Suggested model effort:** Prefer CLI/skill for repeatable coding tasks; MCP for persistent rich exploratory loops\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Developer testing and quality
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/microsoft/playwright-cli>)

### [Prompt Diff](<https://github.com/chaladshop/prompt-diff>)

**What it is:** repo · local · Compare revisions of prompts and run deterministic textual assertions in CI\.

- **Setup:** Use repository Python CLI with its compare command and reviewed fixture prompts\.
- **Access and cost:** MIT code; local estimation without sending prompts to a model\.
- **License:** MIT
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** Text assertions are not behavior tests; estimated pricing can change and must be reviewed\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, dev\-community
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/chaladshop/prompt-diff>) · [Source 2](<https://github.com/chaladshop/prompt-diff/blob/HEAD/README.md>) · [Source 3](<https://github.com/chaladshop/prompt-diff/blob/HEAD/LICENSE>) · [Source 4](<https://dev.to/chaladshop/i-built-6-local-first-mit-agent-skills-mcp-servers-in-pure-python-zero-saas-bloat-36eh>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://dev.to/chaladshop/i-built-6-local-first-mit-agent-skills-mcp-servers-in-pure-python-zero-saas-bloat-36eh>)

### [Promptfoo](<https://github.com/promptfoo/promptfoo>)

**What it is:** repo · local · Compare prompts/models with repeatable eval cases and assertions; distinguish measured behavior from impressions\.

- **Setup:** Install official package; configure providers and synthetic/authorized test cases\.
- **Access and cost:** Each model call can incur expense; hosted features separate\.
- **License:** MIT License
- **Suggested model effort:** Small bounded test corpus first, automatic reruns, escalate effort only if measured result requires it\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Model evaluation and testing
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/promptfoo/promptfoo>)

### [Ragas](<https://github.com/vibrantlabsai/ragas>)

**What it is:** repo · local · Evaluation framework for retrieval and generated\-answer workflows; compare retrieval quality and grounding against curated examples\.

- **Setup:** Install package and design an evaluation dataset with known answers; select explicit metrics\.
- **Access and cost:** Model\-based metric calls and hosted service charges separate\.
- **License:** Apache License 2\.0
- **Suggested model effort:** Use deterministic exact\-answer and retrieval metrics first; judge\-based metrics need human spot checks\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Model evaluation and testing
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/vibrantlabsai/ragas>)

### [rsim](<https://github.com/runtypelabs/rsim>)

**What it is:** repo · local · Inspect simulated agent context, traces and runtime scenarios with explicit reproducible switches\.

- **Setup:** Node20\+; npm install \-\-global @runtypelabs/rsim; use \-\-plan \-\-json and RSIM\_OFFLINE=1 for offline planning/mock runs\.
- **Access and cost:** MIT source; live model tests still cost tokens\.
- **License:** MIT
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** Offline simulations don't prove live agent behavior; distinguish mocked and actual runs\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, hacker\-news
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/runtypelabs/rsim>) · [Source 2](<https://github.com/runtypelabs/rsim/blob/HEAD/README.md>) · [Source 3](<https://github.com/runtypelabs/rsim/blob/HEAD/LICENSE>) · [Source 4](<https://news.ycombinator.com/item?id=50892330>)

**Documented capabilities (missing = unknown):**

- Offline use: **yes** · Offline mock/planning modes only (2026-12-30) · [Evidence 1](<https://github.com/runtypelabs/rsim/blob/HEAD/README.md>)
- Mac compatibility: **yes** · macOS supported (2026-12-30) · [Evidence 1](<https://github.com/runtypelabs/rsim/blob/HEAD/README.md>)
- Codex workflow: **yes** · Codex skill documented (2026-12-30) · [Evidence 1](<https://github.com/runtypelabs/rsim/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://news.ycombinator.com/item?id=50892330>)

### [Ruff](<https://github.com/astral-sh/ruff>)

**What it is:** repo · local · Fast Python linting and formatting to automate mechanical quality checks\.

- **Setup:** Install official Python package or executable; configure project rules\.
- **Access and cost:** No model API cost; CI costs separate\.
- **License:** MIT License
- **Suggested model effort:** No model for formatting; review only substantive lint changes\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Developer testing and quality
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/astral-sh/ruff>)

### [SkillsBench](<https://github.com/benchflow-ai/skillsbench>)

**What it is:** repo · local · Measure whether coding\-agent skills help on a suite of controlled benchmark tasks rather than guessing from one demo\.

- **Setup:** Python/uv workflow; use documented runner, task environments and provider credentials as needed\.
- **Access and cost:** Free benchmark source; model calls and container compute can cost\.
- **License:** Apache\-2\.0
- **Suggested model effort:** High
- **Limits / check first:** Benchmark task distributions and scoring do not establish all\-purpose skill quality; avoid ranking on one sample\. Default\-branch commit dated 2026\-12\-09\.
- **Tags:** general, GitHub community discovery
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/benchflow-ai/skillsbench>) · [Source 2](<https://github.com/benchflow-ai/skillsbench/blob/HEAD/README.md>) · [Source 3](<https://github.com/benchflow-ai/skillsbench/commit/c4fd665ad7221c9071263668fd77adf6ad3703d7>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://github.com/enhansome/enhansome-evals>)

### [trufflehog](<https://github.com/trufflesecurity/trufflehog>)

**What it is:** repo · local · Scan repositories and other supported sources for leaked credentials\.

- **Setup:** Install CLI and scope scan carefully\.
- **Access and cost:** Local CLI; additional products separate
- **License:** AGPL\-3\.0 \(read terms\)
- **Suggested model effort:** High for integration or verification; Medium for routine setup\. Recommendation, not a benchmark\.
- **Limits / check first:** Never expose found secrets; rotate confirmed leaked credentials\.
- **Tags:** security &amp; reliability, local, Security &amp; reliability
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/trufflesecurity/trufflehog>) · [Source 2](<https://github.com/trufflesecurity/trufflehog/blob/main/README.md>) · [Source 3](<https://github.com/trufflesecurity/trufflehog/blob/main/LICENSE>)

### [Vitest](<https://github.com/vitest-dev/vitest>)

**What it is:** repo · local · Fast JavaScript/TypeScript unit tests with Vite\-friendly configuration\.

- **Setup:** Add Vitest to project dependencies and define tests\.
- **Access and cost:** No model API cost; CI compute may cost\.
- **License:** MIT License
- **Suggested model effort:** No reasoning on reruns; Medium to write targeted tests\.
- **Limits / check first:** Unknown — verify before use
- **Tags:** general, Developer testing and quality
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/vitest-dev/vitest>)

## Video &amp; motion graphics

### [CoTracker](<https://github.com/facebookresearch/co-tracker>)

**What it is:** repo · unknown · Track image points through video for motion analysis, stabilization and source\-footage compositing\.

- **Setup:** Python/PyTorch, CoTracker checkpoints\.
- **Access and cost:** Free permitted noncommercial research use; GPU computation\.
- **License:** CC\-BY\-NC\-4\.0 per repo/license; usage restricted\.
- **Suggested model effort:** Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\.
- **Limits / check first:** Tracking is not a rigged character or semantic motion solver; review occluded tracks, rights and terms\. README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. Do not assume commercial usage rights\.
- **Tags:** general, Video tracking, science &amp; education, Science &amp; education, Data, science &amp; visualization
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/facebookresearch/co-tracker>) · [Source 2](<https://github.com/facebookresearch/co-tracker/blob/HEAD/README.md>) · [Source 3](<https://github.com/facebookresearch/co-tracker/blob/HEAD/LICENSE.md>) · [Source 4](<https://github.com/facebookresearch/co-tracker/blob/main/README.md>) · [Source 5](<https://github.com/facebookresearch/co-tracker/blob/main/LICENSE.md>)

### [FFmpeg](<https://github.com/ffmpeg/ffmpeg>)

**What it is:** repo · local · Deterministic trim, encode, loudness measurement, compositing and export pipelines for trailers or clips\.

- **Setup:** Install packaged FFmpeg and FFprobe; choose codecs/filters\.
- **Access and cost:** Free local\.
- **License:** Mainly LGPL\-2\.1\-or\-later; optional components/builds may be GPL/nonfree\.
- **Suggested model effort:** Low
- **Limits / check first:** Check actual build license and codec patents where relevant; encodes aren't quality guarantees\. Repeatable render delivery and media QA; build license can vary\.
- **Tags:** general, Video &amp; audio assembly, Video and media tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/FFmpeg/FFmpeg>) · [Source 2](<https://github.com/FFmpeg/FFmpeg/blob/HEAD/README.md>) · [Source 3](<https://github.com/FFmpeg/FFmpeg/blob/HEAD/LICENSE.md>) · [Source 4](<https://x.com/everyonebpup/status/2137120456121409974>) · [Source 5](<https://ffmpeg.org/download.html>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · Official site links macOS builds\. (2026-12-30) · [Evidence 1](<https://ffmpeg.org/download.html>)

### [ffmpeg\-skill](<https://github.com/kajisho5/ffmpeg-skill>)

**What it is:** repo · unknown · Assist local FFmpeg editing tasks such as captions, format and loudness adjustments\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Public repository metadata verified December 30, 2026
- **License:** License file present; terms not verified
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Check local encoder availability and media rights; never assume automated cuts are accurate\.
- **Tags:** general, Video editing
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/kajisho5/ffmpeg-skill>) · [Source 2](<https://x.com/0xpromptz/status/2133940464193507428>)

### [FramePack](<https://github.com/lllyasviel/framepack>)

**What it is:** repo · local · Longer image\-conditioned video production with compact frame\-history processing and predictable GPU memory\.

- **Setup:** Official requirements mention NVIDIA RTX and at least 6 GB VRAM; choose supported Windows/Linux install\.
- **Access and cost:** Free local code; GPU and model weights\.
- **License:** Apache\-2\.0 code; underlying checkpoint terms separate\.
- **Suggested model effort:** High
- **Limits / check first:** Duration capability doesn't guarantee temporal quality; not confidently supported on Apple M\-series\.
- **Tags:** general, Video generation
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/lllyasviel/FramePack>) · [Source 2](<https://github.com/lllyasviel/FramePack/blob/HEAD/README.md>) · [Source 3](<https://github.com/lllyasviel/FramePack/blob/HEAD/LICENSE>)

### [HandBrake](<https://github.com/handbrake/handbrake>)

**What it is:** repo · local · Transcode finished video into platform\-appropriate codec, size and resolution variants with repeatable presets\.

- **Setup:** Download official release, select encoding settings/preset\.
- **Access and cost:** Free local desktop app/CLI\.
- **License:** GPL\-2\.0\-or\-later\.
- **Suggested model effort:** Low
- **Limits / check first:** Always retain a source master; recompression reduces quality and can alter HDR metadata\.
- **Tags:** general, Video delivery &amp; encoding
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/HandBrake/HandBrake>) · [Source 2](<https://github.com/HandBrake/HandBrake/blob/HEAD/README.markdown>) · [Source 3](<https://github.com/HandBrake/HandBrake/blob/HEAD/LICENSE>)

### [HandOff](<https://github.com/simonheggie/handoff>)

**What it is:** repo · local · Export layered PSD/SVG/OCA and editable composition assets from Blender\.

- **Setup:** Install compositor add\-on; configure File Output node\.
- **Access and cost:** Free local code under GPL\-3\.0; dependencies and assets may carry separate terms\.
- **License:** GPL\-3\.0
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** Verify layer ordering and format fidelity in target tool\. Repository page verified; last maintenance date not independently established\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/SimonHeggie/HandOff>) · [Source 2](<https://blenderartists.org/t/handoff-export-layered-psds-svgs-oca-and-blend-files-from-the-compositor-free-gpl/1660239>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://blenderartists.org/t/handoff-export-layered-psds-svgs-oca-and-blend-files-from-the-compositor-free-gpl/1660239>)

### [HunyuanVideo 1\.5](<https://github.com/tencent-hunyuan/hunyuanvideo-1.5>)

**What it is:** repo · unknown · 8\.3B model for short text/image\-driven video clips and motion tests\.

- **Setup:** PyTorch/CUDA; official minimum GPU memory 14 GB with offload\.
- **Access and cost:** Downloadable model under terms; NVIDIA hardware/cloud cost\.
- **License:** Custom Tencent Hunyuan community license; territorial and usage terms\.
- **Suggested model effort:** High
- **Limits / check first:** Custom terms exclude specified territories; check current license before use/distribution\.
- **Tags:** general, Video generation
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5>) · [Source 2](<https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5/blob/HEAD/README.md>) · [Source 3](<https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5/blob/HEAD/LICENSE>)

### [Kdenlive](<https://github.com/kde/kdenlive>)

**What it is:** repo · local · Nonlinear video editing, multilayer timeline, effects, audio mixing and final delivery\.

- **Setup:** Install packaged editor from project downloads\.
- **Access and cost:** Free local desktop editor\.
- **License:** GPL\-3\.0 code \(see COPYING\); plugins/assets separate\.
- **Suggested model effort:** Low
- **Limits / check first:** Native UI workflow and codecs vary by platform; verify export\. Hands\-on editorial finishing, captions and review\.
- **Tags:** general, Video editor, Video and media tooling
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/KDE/kdenlive>) · [Source 2](<https://github.com/KDE/kdenlive/blob/HEAD/README.md>) · [Source 3](<https://github.com/KDE/kdenlive/blob/HEAD/COPYING>) · [Source 4](<https://kdenlive.org/download>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · Apple silicon and Intel packages; macOS 14\.4\+ listed\. (2026-12-30) · [Evidence 1](<https://kdenlive.org/download>)

### [LTX\-2 / LTX\-2\.5](<https://github.com/lightricks/ltx-2>)

**What it is:** repo · hosted · Audio\-video generation and LoRA training; newer official generation pipeline replacing LTX\-Video's earlier model\.

- **Setup:** Python, supported pipeline, weights and suitable GPU; offload/quantization documented\.
- **Access and cost:** Downloadable subject to model terms; hosted platform optional may cost\.
- **License:** Apache\-2\.0 code; LTX\-2\.x Community License for LTX\-2\.5 models\.
- **Suggested model effort:** High
- **Limits / check first:** Community model license has separate conditions; fast/distilled output differs from production mode\.
- **Tags:** general, Video &amp; audio generation
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/Lightricks/LTX-2>) · [Source 2](<https://github.com/Lightricks/LTX-2/blob/HEAD/README.md>) · [Source 3](<https://github.com/Lightricks/LTX-2/blob/HEAD/LICENSE>) · [Source 4](<https://github.com/Lightricks/LTX-2/blob/HEAD/LICENSE-2_x>) · [Source 5](<https://docs.ltx.io/models/ltx-2-5>)

### [Manim](<https://github.com/manimcommunity/manim>)

**What it is:** repo · local · Programmatic educational diagrams, scientific animations, vector\-style labels and equation reveals\.

- **Setup:** Python; system dependencies such as FFmpeg, fonts, LaTeX optional by scene\.
- **Access and cost:** Free local\.
- **License:** MIT\.
- **Suggested model effort:** Medium \(suggested reasoning effort; not benchmarked\)
- **Limits / check first:** Not a general cinematic character animator; complex scenes take render time\. Educational science videos and reproducible explanations\.
- **Tags:** general, Motion graphics &amp; video, Explainer motion graphics
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/ManimCommunity/manim>) · [Source 2](<https://github.com/ManimCommunity/manim/blob/HEAD/README.md>) · [Source 3](<https://github.com/ManimCommunity/manim/blob/HEAD/LICENSE>) · [Source 4](<https://docs.manim.community/en/stable/installation/uv.html>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · Official macOS installation and dependencies documented\. (2026-12-30) · [Evidence 1](<https://docs.manim.community/en/stable/installation/uv.html>)

### [MLT Multimedia Framework](<https://github.com/mltframework/mlt>)

**What it is:** repo · local · Compose timeline\-based media processing through programmable filters\.

- **Setup:** Build/install MLT and compatible media dependencies\.
- **Access and cost:** Free local code under LGPL\-2\.1; dependencies and assets may carry separate terms\.
- **License:** LGPL\-2\.1
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** Codec and plug\-in rights vary; low\-level API requires integration\. Repository page verified; last maintenance date not independently established\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/mltframework/mlt>) · [Source 2](<https://forum.shotcut.org/t/10bit-frei0r-plugin-format/51173>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://forum.shotcut.org/t/10bit-frei0r-plugin-format/51173>)

### [Nanolize](<https://github.com/nvlabs/nanolize>)

**What it is:** repo · local · Explore official NVIDIA experiments in nano\-coding and procedural 3D/code\-driven video\.

- **Setup:** Python3\.12 via uv, Blender4\.5 LTS, FFmpeg, bubblewrap; full harness requires suitable CUDA/Slurm infrastructure\.
- **Access and cost:** Apache code; high GPU and model costs for full harness\.
- **License:** Apache\-2\.0
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** CPU smoke tests are mocked; not evidence that full production works on modest hardware\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, hacker\-news
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/NVlabs/nanolize>) · [Source 2](<https://github.com/NVlabs/nanolize/blob/HEAD/README.md>) · [Source 3](<https://github.com/NVlabs/nanolize/blob/HEAD/LICENSE>) · [Source 4](<https://news.ycombinator.com/item?id=50810048>)

**Documented capabilities (missing = unknown):**

- Codex workflow: **yes** · Codex plugin/skill documented (2026-12-30) · [Evidence 1](<https://github.com/NVlabs/nanolize/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://news.ycombinator.com/item?id=50810048>)

### [OBS Studio](<https://github.com/obsproject/obs-studio>)

**What it is:** repo · local · Record real gameplay, local app demos and screen/camera footage with controlled audio tracks\.

- **Setup:** Install official package, choose capture sources and encoding settings\.
- **Access and cost:** Free local desktop application\.
- **License:** GPL\-2\.0\-or\-later\.
- **Suggested model effort:** Low
- **Limits / check first:** Ask consent for personal recordings, verify audio tracks and captured frame pacing; capture load can affect gameplay\.
- **Tags:** general, Capture &amp; recording
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/obsproject/obs-studio>) · [Source 2](<https://github.com/obsproject/obs-studio/blob/HEAD/README.rst>) · [Source 3](<https://github.com/obsproject/obs-studio/blob/HEAD/COPYING>) · [Source 4](<https://obsproject.com>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · Free and open source capture/streaming software\. (2026-12-30) · [Evidence 1](<https://obsproject.com>)
- Mac compatibility: **yes** · Official Intel and Apple silicon macOS installers; OS requirements apply\. (2026-12-30) · [Evidence 1](<https://obsproject.com>)

### [OpenChatCut](<https://github.com/0xsline/openchatcut>)

**What it is:** repo · unknown · Local\-first conversational editor with timeline and agent interfaces\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Public repository metadata verified December 30, 2026
- **License:** AGPL\-3\.0
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Review copyleft obligations for modified deployment and separate asset rights\.
- **Tags:** general, Video editing
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/0xsline/OpenChatCut>) · [Source 2](<https://x.com/0xpromptz/status/2133940464193507428>)

### [OpenShot](<https://github.com/openshot/openshot-qt>)

**What it is:** repo · local · Simple timeline editor for quick cuts, titles, image sequences and keyframes\.

- **Setup:** Install platform release; libopenshot dependency in dev builds\.
- **Access and cost:** Free local\.
- **License:** GPL\-3\.0\-or\-later\.
- **Suggested model effort:** Low
- **Limits / check first:** Large/complex edits may benefit from alternative editors; inspect final encode\.
- **Tags:** general, Video editor
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/OpenShot/openshot-qt>) · [Source 2](<https://github.com/OpenShot/openshot-qt/blob/HEAD/README.md>) · [Source 3](<https://github.com/OpenShot/openshot-qt/blob/HEAD/COPYING>)

### [OpenTimelineIO](<https://github.com/academysoftwarefoundation/opentimelineio>)

**What it is:** repo · local · Exchange cut and timeline data across editing tools\.

- **Setup:** Install Python package and required adapters\.
- **Access and cost:** Local; no service required
- **License:** Apache\-2\.0\.
- **Suggested model effort:** Medium for routine setup; High for difficult integration or review\. Recommendation, not a benchmark\.
- **Limits / check first:** It describes edit decisions, not actual media rendering\. OTIO references media rather than storing video; effects/format support varies by adapter\.
- **Tags:** video &amp; editing, local, Video &amp; editing, general, Video interchange &amp; edit automation
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/AcademySoftwareFoundation/OpenTimelineIO>) · [Source 2](<https://github.com/AcademySoftwareFoundation/OpenTimelineIO/blob/main/README.md>) · [Source 3](<https://github.com/AcademySoftwareFoundation/OpenTimelineIO/blob/main/LICENSE.txt>) · [Source 4](<https://github.com/AcademySoftwareFoundation/OpenTimelineIO/blob/HEAD/README.md>) · [Source 5](<https://github.com/AcademySoftwareFoundation/OpenTimelineIO/blob/HEAD/LICENSE.txt>)

### [Phase Viz](<https://github.com/7g3n/phase-viz>)

**What it is:** repo · local · Build audio\-reactive 3D visualizations for user\-provided audio and export browser video\.

- **Setup:** Run local browser app from repository; import your own track/artwork\.
- **Access and cost:** Free local code under MIT; dependencies and assets may carry separate terms\.
- **License:** MIT
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** Export codec availability varies; only use licensed input audio/art\. Last repository push 2026\-11\-18\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/7g3n/phase-viz>) · [Source 2](<https://discourse.threejs.org/t/audio-reactive-3d-visualizer-three-js-web-audio-api-with-in-browser-mp4-export/92234>)

**Documented capabilities (missing = unknown):**

- Browser-based: **yes** · Browser runtime or web interface described by maintainers\. (2026-12-30) · [Evidence 1](<https://github.com/7g3n/phase-viz>) · [Evidence 2](<https://discourse.threejs.org/t/audio-reactive-3d-visualizer-three-js-web-audio-api-with-in-browser-mp4-export/92234>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://discourse.threejs.org/t/audio-reactive-3d-visualizer-three-js-web-audio-api-with-in-browser-mp4-export/92234>)

### [PyAV](<https://github.com/pyav-org/pyav>)

**What it is:** repo · local · Python bindings for FFmpeg with explicit control over streams, packets, timestamps and frame decode\.

- **Setup:** Python 3\.12\+ for current release; wheels bundle FFmpeg for supported platforms\.
- **Access and cost:** Free local\.
- **License:** BSD\-3\-Clause library; FFmpeg build's licenses apply independently\.
- **Suggested model effort:** Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\.
- **Limits / check first:** Correct timestamp/time\-base handling matters; verify A/V sync and native codec support\. README and repository identity checked; no installation, technical benchmark, or pricing verification performed\.
- **Tags:** general, Video &amp; audio programming, video &amp; editing, Video &amp; editing
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/PyAV-Org/PyAV>) · [Source 2](<https://github.com/PyAV-Org/PyAV/blob/HEAD/README.md>) · [Source 3](<https://github.com/PyAV-Org/PyAV/blob/HEAD/LICENSE.txt>) · [Source 4](<https://github.com/PyAV-Org/PyAV/blob/master/README.md>) · [Source 5](<https://github.com/PyAV-Org/PyAV/blob/master/LICENSE.txt>)

### [PySceneDetect](<https://github.com/breakthrough/pyscenedetect>)

**What it is:** repo · local · Detect probable shots and scene cuts, generate scene lists or split material for footage review\.

- **Setup:** Python; install supported FFmpeg/OpenCV dependencies\.
- **Access and cost:** Free local\.
- **License:** BSD\-3\-Clause\.
- **Suggested model effort:** Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\.
- **Limits / check first:** Fades and slow transitions need threshold tuning; scene matches aren't semantic summaries\. README and repository identity checked; no installation, technical benchmark, or pricing verification performed\.
- **Tags:** general, Video analysis, video &amp; editing, Video &amp; editing
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/Breakthrough/PySceneDetect>) · [Source 2](<https://github.com/Breakthrough/PySceneDetect/blob/HEAD/README.md>) · [Source 3](<https://github.com/Breakthrough/PySceneDetect/blob/HEAD/LICENSE>) · [Source 4](<https://github.com/Breakthrough/PySceneDetect/blob/main/README.md>) · [Source 5](<https://github.com/Breakthrough/PySceneDetect/blob/main/LICENSE>)

### [rea\-video](<https://github.com/juneyaooo/rea-video>)

**What it is:** repo · unknown · Break down authorized videos into shot\-level workflow notes\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Public repository metadata verified December 30, 2026
- **License:** Apache\-2\.0
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Only analyze footage and assets you are entitled to use; create original edits\.
- **Tags:** general, Video analysis
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/JuneYaooo/rea-video>) · [Source 2](<https://x.com/renproton/status/2134008163154403406>)

### [Reelpack](<https://github.com/chaladshop/reelpack>)

**What it is:** repo · local · Create cover frames, contact sheets, loudness and technical checks for short\-video exports\.

- **Setup:** Python3\.9\+, Pillow, FFmpeg/FFprobe; pip install \. after review\.
- **Access and cost:** Free local MIT utility; no uploads required\.
- **License:** MIT
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** Not a substitute for rights checks, editorial review or platform\-specific requirements; no reach guarantee\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, dev\-community
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/chaladshop/reelpack>) · [Source 2](<https://github.com/chaladshop/reelpack/blob/HEAD/README.md>) · [Source 3](<https://github.com/chaladshop/reelpack/blob/HEAD/LICENSE>) · [Source 4](<https://dev.to/chaladshop/i-built-6-local-first-mit-agent-skills-mcp-servers-in-pure-python-zero-saas-bloat-36eh>)

**Documented capabilities (missing = unknown):**

- Free local use: **yes** · Free local core (2026-12-30) · [Evidence 1](<https://github.com/chaladshop/reelpack/blob/HEAD/README.md>)
- Offline use: **yes** · Local source media processed without uploads/API (2026-12-30) · [Evidence 1](<https://github.com/chaladshop/reelpack/blob/HEAD/README.md>)
- Mac compatibility: **yes** · macOS FFmpeg setup documented (2026-12-30) · [Evidence 1](<https://github.com/chaladshop/reelpack/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://dev.to/chaladshop/i-built-6-local-first-mit-agent-skills-mcp-servers-in-pure-python-zero-saas-bloat-36eh>)

### [Remotion](<https://github.com/remotion-dev/remotion>)

**What it is:** repo · unknown · React/TypeScript programmatic compositions, reusable lower thirds and frame\-controlled video rendering\.

- **Setup:** Node/React and supported Chromium renderer; optional hosted render costs\.
- **Access and cost:** Free for eligible individuals/nonprofits/for\-profit orgs up to 3 employees; larger companies may require license\.
- **License:** Remotion source\-available license, not unrestricted OSS; current terms allow free use by eligible individuals/small entities\.
- **Suggested model effort:** Medium
- **Limits / check first:** Review latest version\-specific license before commercial use; cannot resell source as a generic renderer\. Educational video, titles and multilingual variants; check commercial terms\.
- **Tags:** general, Motion graphics &amp; video, Explainer motion graphics
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/remotion-dev/remotion>) · [Source 2](<https://github.com/remotion-dev/remotion/blob/HEAD/README.md>) · [Source 3](<https://github.com/remotion-dev/remotion/blob/HEAD/LICENSE.md>) · [Source 4](<https://www.remotion.dev/license>) · [Source 5](<https://x.com/everyonebpup/status/2137120456121409974>)

### [RIFE](<https://github.com/hzwer/eccv2022-rife>)

**What it is:** repo · local · Neural frame interpolation for smoother animations and game capture postproduction\.

- **Setup:** Python/PyTorch or compatible ncnn integration; supply frame/video input\.
- **Access and cost:** Free local; GPU helpful\.
- **License:** MIT code; check checkpoint terms\.
- **Suggested model effort:** Medium
- **Limits / check first:** Interpolation is synthetic and can distort occlusion/cuts; not new genuine gameplay frames\.
- **Tags:** general, Video enhancement
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/hzwer/ECCV2022-RIFE>) · [Source 2](<https://github.com/hzwer/ECCV2022-RIFE/blob/HEAD/README.md>) · [Source 3](<https://github.com/hzwer/ECCV2022-RIFE/blob/HEAD/LICENSE>)

### [Shotcut](<https://github.com/mltframework/shotcut>)

**What it is:** repo · local · Edit video locally; new 27\.1 alpha exposes local MCP control for undoable operations\.

- **Setup:** Install stable release or isolate optional alpha preview\.
- **Access and cost:** Free GPL editor; 27\.1 alpha features may change\.
- **License:** GPL\-3\.0
- **Suggested model effort:** Suggested: Medium for setup; High for complex integration and verification \(not benchmarked\)\.
- **Limits / check first:** Vulkan/MCP is alpha December 2026; do not assume production stability\. Repository page verified; last maintenance date not independently established\.
- **Tags:** community\-discovery, creative workflow
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/mltframework/shotcut>) · [Source 2](<https://forum.shotcut.org/t/try-out-alpha-version-26-12-26-a-preview-of-27-1/52454>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://forum.shotcut.org/t/try-out-alpha-version-26-12-26-a-preview-of-27-1/52454>)

### [video\-use](<https://github.com/browser-use/video-use>)

**What it is:** repo · unknown · Helps coding agents carry out video edits through an explicit workflow\.

- **Setup:** Unknown — verify before use
- **Access and cost:** Public repository metadata verified December 30, 2026
- **License:** MIT
- **Suggested model effort:** Unknown — verify before use
- **Limits / check first:** Keep input media permissions and export checks separate\.
- **Tags:** general, Video editing
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/browser-use/video-use>) · [Source 2](<https://x.com/0xpromptz/status/2133940464193507428>)

### [Video2X](<https://github.com/k4yt3x/video2x>)

**What it is:** repo · local · Integrated upscale and frame interpolation using multiple local neural algorithms\.

- **Setup:** Choose release/container with supported Vulkan/GPU backend\.
- **Access and cost:** Free local; GPU/container resources\.
- **License:** AGPL\-3\.0 project; bundled engines depend on separate licenses\.
- **Suggested model effort:** Medium
- **Limits / check first:** Artistic texture and motion changes need frame review; no evidence restored details were real\.
- **Tags:** general, Video enhancement
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/k4yt3x/video2x>) · [Source 2](<https://github.com/k4yt3x/video2x/blob/HEAD/README.md>) · [Source 3](<https://github.com/k4yt3x/video2x/blob/HEAD/LICENSE>)

### [VideoShell](<https://github.com/parzivalhack/videoshell>)

**What it is:** repo · local · Replay actual terminal command output and timing into a video instead of filming a terminal window\.

- **Setup:** Python3\.9\+; follow official pip install instructions, macOS source build; Bash/Zsh/PowerShell supported\.
- **Access and cost:** Apache source; render resources separate\.
- **License:** Apache\-2\.0
- **Suggested model effort:** Suggested Medium for routine use; High for integration or difficult debugging\. Judgment, not benchmark\.
- **Limits / check first:** Commands/output can leak secrets; review captures and use synthetic demos when possible\. Primary documentation reviewed; runtime and performance not independently tested\.
- **Tags:** community, hacker\-news
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/ParzivalHack/VideoShell>) · [Source 2](<https://github.com/ParzivalHack/VideoShell/blob/HEAD/README.md>) · [Source 3](<https://github.com/ParzivalHack/VideoShell/blob/HEAD/LICENSE.md>) · [Source 4](<https://news.ycombinator.com/item?id=51021839>)

**Documented capabilities (missing = unknown):**

- Mac compatibility: **yes** · macOS source setup documented (2026-12-30) · [Evidence 1](<https://github.com/ParzivalHack/VideoShell/blob/HEAD/README.md>)

**Community discovery (not primary capability evidence):** [Discussion 1](<https://news.ycombinator.com/item?id=51021839>)

### [Wan2\.2](<https://github.com/wan-video/wan2.2>)

**What it is:** repo · unknown · Text/image\-to\-video, speech\-driven video and character\-motion model variants for shots and storyboards\.

- **Setup:** Python/PyTorch or supported ComfyUI workflows; choose 5B/14B variants\.
- **Access and cost:** Free downloadable code/weights; GPU compute/cloud charges possible\.
- **License:** Apache\-2\.0 repository; check individual released model cards\.
- **Suggested model effort:** Extra High \(suggested reasoning effort; not benchmarked\)
- **Limits / check first:** Large variants aren't low\-memory; test motion consistency and model license\. Original previsualization; distinguish generated footage from actual gameplay\.
- **Tags:** general, Video generation, Generative visual assets, Image generation &amp; design
- **Primary-source evidence (2026-12-30):** [Source 1](<https://github.com/Wan-Video/Wan2.2>) · [Source 2](<https://github.com/Wan-Video/Wan2.2/blob/HEAD/README.md>) · [Source 3](<https://github.com/Wan-Video/Wan2.2/blob/HEAD/LICENSE.txt>) · [Source 4](<https://x.com/everyonebpup/status/2137120456121409974>)

# Compact verified link index

Primary destination checked; unreviewed detail remains unknown.

## 3D modeling &amp; animation

| Resource | Use case | Access / license | Suggested effort | Notes | Source |
| --- | --- | --- | --- | --- | --- |
| [Animation Nodes](<https://github.com/jacqueslucke/animation_nodes>) | Explore procedural node\-based animation in Blender\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Not established from repository metadata; inspect terms | High \(suggested reasoning effort; not benchmarked\) | Check Blender compatibility; study reusable animation graphs\. | [Source 1](<https://github.com/JacquesLucke/animation_nodes>) |
| [Articulate Anything](<https://github.com/vlongle/articulate-anything>) | Study methods for inferring joints in ordinary movable 3D objects\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · Not established from repository metadata; inspect terms | Extra High \(suggested reasoning effort; not benchmarked\) | Experimental door, prop and toy articulation; validate constraints\. | [Source 1](<https://github.com/vlongle/articulate-anything>) |
| [Blender Agent Skills](<https://github.com/digitalkeed/blender-agent-skills>) | Consult focused rules for visual art direction and Blender tasks\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Not established from repository metadata; inspect terms | Medium \(suggested reasoning effort; not benchmarked\) | Choose only needed skill for lighting or composition\. | [Source 1](<https://github.com/digitalkeed/blender-agent-skills>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Blender Cinematic Loops](<https://github.com/amirmushichge/blender-cinematic-loops>) | Create repeatable cinematic camera and loop review workflows in Blender\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Not established from repository metadata; inspect terms | High \(suggested reasoning effort; not benchmarked\) | Trailer cutaways and camera choreography\. | [Source 1](<https://github.com/amirmushichge/blender-cinematic-loops>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Blender Claude Plugin](<https://github.com/ra100/blender-claude-plugin>) | Explore a Claude\-specific Blender plugin route\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | Medium \(suggested reasoning effort; not benchmarked\) | Compare with Codex\-compatible options before choosing; no automatic installation\. | [Source 1](<https://github.com/ra100/blender-claude-plugin>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Blender Game Skills](<https://github.com/majidmanzarpour/blender-game-skills>) | Consult agent routines for game\-ready asset creation in Blender\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Verify scale, topology, UVs, rig and export in a small test\. | [Source 1](<https://github.com/majidmanzarpour/blender-game-skills>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Blender MCP](<https://github.com/ahujasid/mcp-for-blender>) | Let an agent inspect and manipulate a live Blender project\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · GPL\-3\.0 | High \(suggested reasoning effort; not benchmarked\) | Model and scene iteration after checking a disposable scene and permissions\. | [Source 1](<https://github.com/ahujasid/mcp-for-blender>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Blender Skills](<https://github.com/el4cteo/blender-skills>) | Consult agent guidance for Blender modeling, animation and rendering\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | Medium \(suggested reasoning effort; not benchmarked\) | Pick one step\-specific recipe and review actual work\. | [Source 1](<https://github.com/EL4CTEO/blender-skills>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Blender Skills \(arjun988\)](<https://github.com/arjun988/blender-skills>) | Consult Blender\-focused reusable agent instructions\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | Medium \(suggested reasoning effort; not benchmarked\) | Choose a narrowly scoped skill and verify actions locally\. | [Source 1](<https://github.com/arjun988/blender-skills>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Blenderwright](<https://github.com/holdmybeer-gg/blenderwright>) | Automate Blender scene editing and rendering through agent\-friendly interfaces\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Local model and scene iteration; compare available operations first\. | [Source 1](<https://github.com/HoldMyBeer-gg/blenderwright>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Bob](<https://github.com/bndrwe/bob>) | Explore an agent\-oriented compact 3D modeling and rendering engine\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Isolated generated prop and material previews\. | [Source 1](<https://github.com/Bndrwe/bob>) · [Source 2](<https://x.com/bndrw88/status/2134160695298244798>) · [Source 3](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [C\+\+ 3D Styles](<https://github.com/petergpt/cpp-3d-styles>) | Study code\-authored 3D visual styles and rendering patterns\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Small exploratory visual prototype\. | [Source 1](<https://github.com/petergpt/cpp-3d-styles>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Camera Shakify](<https://github.com/eatthefuture/camera_shakify>) | Add editable camera\-shake patterns to Blender animation\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Not established from repository metadata; inspect terms | Medium \(suggested reasoning effort; not benchmarked\) | Cinematic movement where needed, with restrained amplitudes\. | [Source 1](<https://github.com/EatTheFuture/camera_shakify>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Charbaby](<https://github.com/directed-games/charbaby>) | Explore reference\-image\-based character reconstruction and rigging\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | Extra High \(suggested reasoning effort; not benchmarked\) | Experimental avatar candidates; evaluate GPU needs and consent\. | [Source 1](<https://github.com/directed-games/charbaby>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Closed Chain IK](<https://github.com/gkjohnson/closed-chain-ik-js>) | Solve articulated joint chains and inverse kinematics in JavaScript\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · Apache\-2\.0 | High \(suggested reasoning effort; not benchmarked\) | Constrained character contact and nonweapon mechanical animation\. | [Source 1](<https://github.com/gkjohnson/closed-chain-ik-js>) |
| [DCC MCP Blender](<https://github.com/dcc-mcp/dcc-mcp-blender>) | Expose Blender operations to wider DCC workflows through MCP\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Studio integration after compatibility and permission review\. | [Source 1](<https://github.com/dcc-mcp/dcc-mcp-blender>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [DollKit](<https://github.com/king78122/dollkit>) | Explore modular character creation tooling\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Reference pipeline for original character variants and separate props\. | [Source 1](<https://github.com/king78122/dollkit>) |
| [fabric\.js](<https://github.com/fabricjs/fabric.js>) | Build editable object\-based graphics on HTML canvas\. | Public code/link; setup, weights, third\-party accounts, and runtime costs not independently verified\. · MIT | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. | [Source 1](<https://github.com/fabricjs/fabric.js>) · [Source 2](<https://github.com/fabricjs/fabric.js/blob/master/README.md>) · [Source 3](<https://github.com/fabricjs/fabric.js/blob/master/LICENSE>) |
| [Gaffer](<https://github.com/gregzaal/gaffer>) | Manage scene lighting and HDRI organization inside Blender\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Not established from repository metadata; inspect terms | Medium \(suggested reasoning effort; not benchmarked\) | Compare lighting variants without rebuilding the model\. | [Source 1](<https://github.com/gregzaal/Gaffer>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [GameRig](<https://github.com/arminando/gamerig>) | Prepare a game\-friendly character skeleton in Blender\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · GPL\-2\.0 | High \(suggested reasoning effort; not benchmarked\) | Character animation export and engine\-compatible joints\. | [Source 1](<https://github.com/Arminando/GameRig>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [GarmentCode](<https://github.com/maria-korosteleva/garmentcode>) | Create parametric sewing\-pattern representations for clothing\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Original costume designs and cloth preparation; validate fit in motion\. | [Source 1](<https://github.com/maria-korosteleva/GarmentCode>) |
| [gifenc](<https://github.com/mattdesl/gifenc>) | Encode animated or static GIF images from JavaScript pixel data\. | Public code/link; setup, weights, third\-party accounts, and runtime costs not independently verified\. · MIT | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. | [Source 1](<https://github.com/mattdesl/gifenc>) · [Source 2](<https://github.com/mattdesl/gifenc/blob/main/README.md>) · [Source 3](<https://github.com/mattdesl/gifenc/blob/main/LICENSE.md>) |
| [glTF Blender IO](<https://github.com/khronosgroup/gltf-blender-io>) | Import and export glTF scenes from Blender\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Apache\-2\.0 | High \(suggested reasoning effort; not benchmarked\) | Transfer original game assets and animations into browser engines\. | [Source 1](<https://github.com/KhronosGroup/glTF-Blender-IO>) |
| [glTF JSX](<https://github.com/pmndrs/gltfjsx>) | Convert a glTF scene into reusable React Three Fiber component source\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | Medium \(suggested reasoning effort; not benchmarked\) | Organize imported assets for React projects only\. | [Source 1](<https://github.com/pmndrs/gltfjsx>) |
| [glTF Sample Assets](<https://github.com/khronosgroup/gltf-sample-assets>) | Test loaders against standardized sample models\. | Public sample collection; individual assets have separate licenses and credits\. · Repository label not sufficient; inspect individual sample license\. | Medium \(suggested reasoning effort; not benchmarked\) | Debug asset pipelines; check individual sample attribution and license\. | [Source 1](<https://github.com/KhronosGroup/glTF-Sample-Assets>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [glTF Specification](<https://github.com/khronosgroup/gltf>) | Read the asset\-interchange specification and extension documentation\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Not established from repository metadata; inspect terms | Medium \(suggested reasoning effort; not benchmarked\) | Resolve model\-import, animation and material compatibility questions\. | [Source 1](<https://github.com/KhronosGroup/glTF>) |
| [glTF Transform](<https://github.com/donmccurdy/gltf-transform>) | Inspect and optimize glTF assets using a programmable pipeline\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Compress and prepare game assets; visually check transformed outputs\. | [Source 1](<https://github.com/donmccurdy/glTF-Transform>) |
| [GNM](<https://github.com/google/gnm>) | Study model\-based human head reconstruction\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Apache\-2\.0 | Extra High \(suggested reasoning effort; not benchmarked\) | Consenting reference imagery and research avatar experiments\. | [Source 1](<https://github.com/google/GNM>) |
| [Handcraft](<https://github.com/kevintngo/handcraft>) | Explore a hand\-motion asset workflow for animated characters\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Check gesture consistency, hand contact and asset\-specific license\. | [Source 1](<https://github.com/kevintngo/handcraft>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [HumanML3D](<https://github.com/ericguo5513/humanml3d>) | Explore research pairing movement sequences with language annotations\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Research motion representations; dataset usage has separate terms\. | [Source 1](<https://github.com/EricGuo5513/HumanML3D>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Humanoit](<https://github.com/azakhary/humanoit>) | Customize browser\-based human\-like character models and poses\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Block out an original character before exporting or adapting\. | [Source 1](<https://github.com/azakhary/humanoit>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [HY Motion 1\.0](<https://github.com/tencent-hunyuan/hy-motion-1.0>) | Study text\-to\-motion generation for humans\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · Not established from repository metadata; inspect terms | Extra High \(suggested reasoning effort; not benchmarked\) | Build candidate motion with physically plausible contact and retargeting review\. | [Source 1](<https://github.com/Tencent-Hunyuan/HY-Motion-1.0>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Kimodo](<https://github.com/nv-tlabs/kimodo>) | Study controlled human motion synthesis and constraints\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · Apache\-2\.0 | Extra High \(suggested reasoning effort; not benchmarked\) | Prototype believable body movements; require compatible model/hardware\. | [Source 1](<https://github.com/nv-tlabs/kimodo>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Kimodo C\+\+](<https://github.com/localai-org/kimodo.cpp>) | Evaluate a C\+\+ pathway for the Kimodo motion workflow\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · Apache\-2\.0 | High \(suggested reasoning effort; not benchmarked\) | Local experimental motion processing; check model formats and hardware\. | [Source 1](<https://github.com/localai-org/kimodo.cpp>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [KTX Software](<https://github.com/khronosgroup/ktx-software>) | Process KTX texture containers and compression workflows\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Not established from repository metadata; inspect terms | High \(suggested reasoning effort; not benchmarked\) | Game texture pipeline with GPU\-format compatibility checks\. | [Source 1](<https://github.com/KhronosGroup/KTX-Software>) |
| [MagicArticulate](<https://github.com/seed3d/magicarticulate>) | Study automated articulation and skeleton\-related 3D research\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · Apache\-2\.0 | Extra High \(suggested reasoning effort; not benchmarked\) | Experimental movable assets; validate joints and constraints\. | [Source 1](<https://github.com/Seed3D/MagicArticulate>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [MCP Blender Agent](<https://github.com/pobruno/mcp-blender-agent>) | Inspect a Blender\-to\-agent connection and its tool surface\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Compare integration capability in a test scene\. | [Source 1](<https://github.com/PoBruno/mcp-blender-agent>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Mesh 2 Hair](<https://github.com/vibegameengine/mesh-2-hair>) | Study converting mesh representations into strand\-like hair assets\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Detailed avatar hairstyles, subject to browser and GPU compatibility\. | [Source 1](<https://github.com/vibegameengine/mesh-2-hair>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [MMPose](<https://github.com/open-mmlab/mmpose>) | Estimate pose keypoints in images and recordings\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · Apache\-2\.0 | High \(suggested reasoning effort; not benchmarked\) | Extract consenting motion references for animation; inspect occlusions\. | [Source 1](<https://github.com/open-mmlab/mmpose>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Model Viewer](<https://github.com/google/model-viewer>) | Embed an interactive glTF model in a webpage with camera controls\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Apache\-2\.0 | Medium \(suggested reasoning effort; not benchmarked\) | Quick inspection of exported characters, vehicles and props\. | [Source 1](<https://github.com/google/model-viewer>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Motion Diffusion Model](<https://github.com/guytevet/motion-diffusion-model>) | Study text\-conditioned human motion generation research\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · MIT | Extra High \(suggested reasoning effort; not benchmarked\) | Research movement candidates; use compatible licensed models and data\. | [Source 1](<https://github.com/GuyTevet/motion-diffusion-model>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [MPFB2](<https://github.com/makehumancommunity/mpfb2>) | Build configurable human character base meshes in Blender\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Not established from repository metadata; inspect terms | High \(suggested reasoning effort; not benchmarked\) | Original avatar proportions and skeleton foundations\. | [Source 1](<https://github.com/makehumancommunity/mpfb2>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [paper\.js](<https://github.com/paperjs/paper.js>) | Construct and manipulate vector geometry in the browser\. | Public code/link; setup, weights, third\-party accounts, and runtime costs not independently verified\. · MIT | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. | [Source 1](<https://github.com/paperjs/paper.js>) · [Source 2](<https://github.com/paperjs/paper.js/blob/main/README.md>) · [Source 3](<https://github.com/paperjs/paper.js/blob/main/LICENSE.txt>) |
| [Procedural Animation Skill](<https://github.com/remi-kailli/blender-procedural-animation-skill>) | Reference structured agent routines for Blender animations\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Not established from repository metadata; inspect terms | Medium \(suggested reasoning effort; not benchmarked\) | Repeatable camera blocks and motion checks\. | [Source 1](<https://github.com/remi-kailli/blender-procedural-animation-skill>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Puppeteer](<https://github.com/seed3d/puppeteer>) | Explore integrated character rigging and animation research\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · Apache\-2\.0 | Extra High \(suggested reasoning effort; not benchmarked\) | Evaluate a spare rig; inspect supported formats and model weights\. | [Source 1](<https://github.com/Seed3D/Puppeteer>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Quixel Megascans](<https://quixel.com/news/update-megascans-are-going-free-again>) | Find photographed material and object scans for selected scene surfaces\. | Publisher announced free asset access; verify current Fab listing · Fab Standard License and individual asset terms; do not redistribute raw assets | Medium \(suggested reasoning effort; not benchmarked\) | Choose only needed assets and compress for browser testing\. | [Source 1](<https://quixel.com/news/update-megascans-are-going-free-again>) |
| [rigby2d](<https://github.com/jaisurya-dev-art/rigby2d>) | Prototype 2D skeletal animation and lip\-sync workflows\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/jaisurya-dev-art/rigby2d>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [rive\-wasm](<https://github.com/rive-app/rive-wasm>) | Integrate Rive runtime animations into web projects; editor/services terms separate\. | Public code/link; setup, weights, third\-party accounts, and runtime costs not independently verified\. · MIT | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. | [Source 1](<https://github.com/rive-app/rive-wasm>) · [Source 2](<https://github.com/rive-app/rive-wasm/blob/master/README.md>) · [Source 3](<https://github.com/rive-app/rive-wasm/blob/master/LICENSE>) |
| [Sculta](<https://github.com/wrong-nebula/sculta>) | Explore a code\-friendly modeling engine for editable forms\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Test an isolated mechanical or architectural prop\. | [Source 1](<https://github.com/wrong-nebula/sculta>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [TalkingHead](<https://github.com/met4citizen/talkinghead>) | Animate compatible talking 3D avatars with speech and lip synchronization\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Original narration presenters and original game dialogue characters\. | [Source 1](<https://github.com/met4citizen/TalkingHead>) |
| [Three Avatar](<https://github.com/verseengine/three-avatar>) | Explore browser avatar animation and control helpers\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Character locomotion, gestures and rig retargeting in Three\.js\. | [Source 1](<https://github.com/VerseEngine/three-avatar>) |
| [Three VRM](<https://github.com/pixiv/three-vrm>) | Load and animate compatible VRM avatars in Three\.js\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Avatar integration and expression tests with licensed models\. | [Source 1](<https://github.com/pixiv/three-vrm>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [UniRig](<https://github.com/vast-ai-research/unirig>) | Explore automatic skeletal rigging and skinning of 3D objects\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · MIT | Extra High \(suggested reasoning effort; not benchmarked\) | Prepare expressive characters or articulated props; validate motion after export\. | [Source 1](<https://github.com/VAST-AI-Research/UniRig>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [URDF Loaders](<https://github.com/gkjohnson/urdf-loaders>) | Load articulated models for ordinary robot and machine visualization\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Apache\-2\.0 | High \(suggested reasoning effort; not benchmarked\) | Educational visual mechanisms and animation; validate joint hierarchy\. | [Source 1](<https://github.com/gkjohnson/urdf-loaders>) |
| [WHAM](<https://github.com/yohanshin/wham>) | Study world\-coordinate human motion reconstruction from video\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · MIT | Extra High \(suggested reasoning effort; not benchmarked\) | Motion reference from consenting performers; check camera conditions\. | [Source 1](<https://github.com/yohanshin/WHAM>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Wiggle Bones](<https://github.com/hans-xwh/wiggle-bones>) | Add secondary motion using Blender bone\-based dynamics\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · GPL\-3\.0 | High \(suggested reasoning effort; not benchmarked\) | Hair, clothing and loose accessory movement\. | [Source 1](<https://github.com/Hans-xwh/wiggle-bones>) |

## Agents, MCP &amp; integrations

| Resource | Use case | Access / license | Suggested effort | Notes | Source |
| --- | --- | --- | --- | --- | --- |
| [A2A](<https://github.com/a2aproject/a2a>) | Interoperability protocol for exchanging tasks and messages across agent implementations\. | Public code/link; setup, weights, third\-party accounts, and runtime costs not independently verified\. · Apache\-2\.0 | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. | [Source 1](<https://github.com/a2aproject/A2A>) · [Source 2](<https://github.com/a2aproject/A2A/blob/main/README.md>) · [Source 3](<https://github.com/a2aproject/A2A/blob/main/LICENSE>) |
| [apify\-mcp\-server](<https://github.com/apify/apify-mcp-server>) | Expose Apify actors and data\-extraction capabilities through MCP; platform terms apply\. | Public repository; underlying provider accounts, hosted infrastructure or API usage may cost\. Verify terms first\. · MIT | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. Verify server permission scope and use least\-privilege credentials\. | [Source 1](<https://github.com/apify/apify-mcp-server>) · [Source 2](<https://github.com/apify/apify-mcp-server/blob/master/README.md>) · [Source 3](<https://github.com/apify/apify-mcp-server/blob/master/LICENSE.md>) |
| [brave\-search\-mcp\-server](<https://github.com/brave/brave-search-mcp-server>) | Connect an MCP agent to Brave search results; search API limits may apply\. | Public repository; underlying provider accounts, hosted infrastructure or API usage may cost\. Verify terms first\. · MIT | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. Verify server permission scope and use least\-privilege credentials\. | [Source 1](<https://github.com/brave/brave-search-mcp-server>) · [Source 2](<https://github.com/brave/brave-search-mcp-server/blob/main/README.md>) · [Source 3](<https://github.com/brave/brave-search-mcp-server/blob/main/LICENSE>) |
| [composio](<https://github.com/composiohq/composio>) | Integrate agents with third\-party applications through managed or documented tool connections\. | Public repository; underlying provider accounts, hosted infrastructure or API usage may cost\. Verify terms first\. · MIT | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. Verify server permission scope and use least\-privilege credentials\. | [Source 1](<https://github.com/ComposioHQ/composio>) · [Source 2](<https://github.com/ComposioHQ/composio/blob/next/README.md>) · [Source 3](<https://github.com/ComposioHQ/composio/blob/next/LICENSE>) |
| [exa\-mcp\-server](<https://github.com/exa-labs/exa-mcp-server>) | Expose a web\-search service to MCP\-compatible assistants\. | Public repository; underlying provider accounts, hosted infrastructure or API usage may cost\. Verify terms first\. · MIT | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. Verify server permission scope and use least\-privilege credentials\. | [Source 1](<https://github.com/exa-labs/exa-mcp-server>) · [Source 2](<https://github.com/exa-labs/exa-mcp-server/blob/main/README.md>) · [Source 3](<https://github.com/exa-labs/exa-mcp-server/blob/main/LICENSE>) |
| [firecrawl\-mcp\-server](<https://github.com/firecrawl/firecrawl-mcp-server>) | Provide Firecrawl web content extraction tools through MCP\. | Public repository; underlying provider accounts, hosted infrastructure or API usage may cost\. Verify terms first\. · MIT | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. Verify server permission scope and use least\-privilege credentials\. | [Source 1](<https://github.com/firecrawl/firecrawl-mcp-server>) · [Source 2](<https://github.com/firecrawl/firecrawl-mcp-server/blob/main/README.md>) · [Source 3](<https://github.com/firecrawl/firecrawl-mcp-server/blob/main/LICENSE>) |
| [magic\-mcp](<https://github.com/21st-dev/magic-mcp>) | Agent\-facing UI component generation and discovery; inspect generated component dependencies\. | Public repository; underlying provider accounts, hosted infrastructure or API usage may cost\. Verify terms first\. · ISC | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. Verify server permission scope and use least\-privilege credentials\. | [Source 1](<https://github.com/21st-dev/magic-mcp>) · [Source 2](<https://github.com/21st-dev/magic-mcp/blob/main/README.md>) · [Source 3](<https://github.com/21st-dev/magic-mcp/blob/main/LICENSE>) |
| [mcp](<https://github.com/awslabs/mcp>) | Collection of AWS\-related MCP servers for agent\-assisted cloud development and operations\. | Public repository; underlying provider accounts, hosted infrastructure or API usage may cost\. Verify terms first\. · Apache\-2\.0 | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. Verify server permission scope and use least\-privilege credentials\. | [Source 1](<https://github.com/awslabs/mcp>) · [Source 2](<https://github.com/awslabs/mcp/blob/main/README.md>) · [Source 3](<https://github.com/awslabs/mcp/blob/main/LICENSE>) |
| [n8n\-mcp](<https://github.com/czlonkowski/n8n-mcp>) | Provide n8n node and workflow context to MCP\-capable tools\. | Public repository; underlying provider accounts, hosted infrastructure or API usage may cost\. Verify terms first\. · MIT | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. Verify server permission scope and use least\-privilege credentials\. | [Source 1](<https://github.com/czlonkowski/n8n-mcp>) · [Source 2](<https://github.com/czlonkowski/n8n-mcp/blob/main/README.md>) · [Source 3](<https://github.com/czlonkowski/n8n-mcp/blob/main/LICENSE>) |
| [tavily\-mcp](<https://github.com/tavily-ai/tavily-mcp>) | Provide Tavily web\-search and extraction capabilities to MCP\-compatible agents\. | Public repository; underlying provider accounts, hosted infrastructure or API usage may cost\. Verify terms first\. · Unknown; not independently verified | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. Verify server permission scope and use least\-privilege credentials\. | [Source 1](<https://github.com/tavily-ai/tavily-mcp>) · [Source 2](<https://github.com/tavily-ai/tavily-mcp/blob/main/README.md>) |

## AI models &amp; inference

| Resource | Use case | Access / license | Suggested effort | Notes | Source |
| --- | --- | --- | --- | --- | --- |
| [claude\-cookbooks](<https://github.com/anthropics/claude-cookbooks>) | Learn Claude API patterns using worked examples\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested Medium for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/anthropics/claude-cookbooks>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [claude\-quickstarts](<https://github.com/anthropics/claude-quickstarts>) | Explore starter applications for integrating the Claude API\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested Medium for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/anthropics/claude-quickstarts>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |

## Audio, speech &amp; sound

| Resource | Use case | Access / license | Suggested effort | Notes | Source |
| --- | --- | --- | --- | --- | --- |
| [ACE\-Step 1\.5](<https://github.com/ace-music/ace-step-1.5>) | Research an original music\-generation workflow with reusable model code\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Soundtrack experiments only when requested and license and hardware permit\. | [Source 1](<https://github.com/ACE-Music/ACE-Step-1.5>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [GPT SoVITS](<https://github.com/rvc-boss/gpt-sovits>) | Study voice synthesis and adaptation workflows using authorized voices\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Original speech production with explicit consent; check language and model terms\. | [Source 1](<https://github.com/RVC-Boss/GPT-SoVITS>) |
| [Howler\.js](<https://github.com/goldfire/howler.js>) | Control playback, volume and spatial audio in browser games\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · MIT | Medium \(suggested reasoning effort; not benchmarked\) | Playback of original or licensed sound effects and ambiences\. | [Source 1](<https://github.com/goldfire/howler.js>) |
| [jsfxr](<https://github.com/chr15m/jsfxr>) | Synthesize short retro\-style nonmusical game sound effects from parameters\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · Unlicense | Medium \(suggested reasoning effort; not benchmarked\) | Original interaction cues, pickups and menu clicks\. | [Source 1](<https://github.com/chr15m/jsfxr>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [kokoro\-onnx](<https://github.com/thewh1teagle/kokoro-onnx>) | Run supported Kokoro speech synthesis models through ONNX\. | Public code/link; setup, weights, third\-party accounts, and runtime costs not independently verified\. · MIT | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. Weight terms and language performance need separate checks\. | [Source 1](<https://github.com/thewh1teagle/kokoro-onnx>) · [Source 2](<https://github.com/thewh1teagle/kokoro-onnx/blob/main/README.md>) · [Source 3](<https://github.com/thewh1teagle/kokoro-onnx/blob/main/LICENSE>) |
| [librosa](<https://github.com/librosa/librosa>) | Analyze audio features in Python\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · ISC | Medium \(suggested reasoning effort; not benchmarked\) | Measure onset, rhythm or voice\-level structures for owned recordings\. | [Source 1](<https://github.com/Librosa/librosa>) |
| [MMAudio](<https://github.com/hkchengrex/mmaudio>) | Study generating sound effects conditioned on video and text\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · MIT | Extra High \(suggested reasoning effort; not benchmarked\) | Original footage sound design; model weight and GPU needs vary\. | [Source 1](<https://github.com/hkchengrex/MMAudio>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Music Box Tracker](<https://github.com/indywh/music-box-tracker>) | Explore tracker\-style procedural sound design interfaces\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · AGPL\-3\.0 | Medium \(suggested reasoning effort; not benchmarked\) | Original retro audio experiments only when required\. | [Source 1](<https://github.com/IndyWH/music-box-tracker>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [OpenUtau](<https://github.com/openutau/openutau>) | Open singing\-voice editing environment; verify voicebank licenses and permitted use\. | Public code/link; setup, weights, third\-party accounts, and runtime costs not independently verified\. · MIT | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. Voicebank/model licensing, consent, and music rights are separate\. | [Source 1](<https://github.com/openutau/OpenUtau>) · [Source 2](<https://github.com/openutau/OpenUtau/blob/master/README.md>) · [Source 3](<https://github.com/openutau/OpenUtau/blob/master/LICENSE.txt>) |
| [Qwen3\-ASR](<https://github.com/qwenlm/qwen3-asr>) | Explore supported automatic speech recognition models and transcription workflows\. | Public code/link; setup, weights, third\-party accounts, and runtime costs not independently verified\. · Apache\-2\.0 | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. Weight terms and language performance need separate checks\. | [Source 1](<https://github.com/QwenLM/Qwen3-ASR>) · [Source 2](<https://github.com/QwenLM/Qwen3-ASR/blob/main/README.md>) · [Source 3](<https://github.com/QwenLM/Qwen3-ASR/blob/main/LICENSE>) |
| [Tone\.js](<https://github.com/tonejs/tone.js>) | Schedule synthesized audio events through browser audio tools\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · MIT | Medium \(suggested reasoning effort; not benchmarked\) | Nonmusical interactive sound effects and timing; original composition only as requested\. | [Source 1](<https://github.com/Tonejs/Tone.js>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [wavesurfer\.js](<https://github.com/katspaugh/wavesurfer.js>) | Visualize and interact with waveforms in web audio interfaces\. | Public code/link; setup, weights, third\-party accounts, and runtime costs not independently verified\. · BSD\-3\-Clause | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. | [Source 1](<https://github.com/katspaugh/wavesurfer.js>) · [Source 2](<https://github.com/katspaugh/wavesurfer.js/blob/main/README.md>) · [Source 3](<https://github.com/katspaugh/wavesurfer.js/blob/main/LICENSE>) |
| [Web Audio API](<https://github.com/webaudio/web-audio-api>) | Consult the browser audio specification and issue discussions\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · Not established from repository metadata; inspect terms | High \(suggested reasoning effort; not benchmarked\) | Verify spatial audio, event scheduling and audio\-worklet behavior\. | [Source 1](<https://github.com/WebAudio/web-audio-api>) |

## Automation &amp; productivity

| Resource | Use case | Access / license | Suggested effort | Notes | Source |
| --- | --- | --- | --- | --- | --- |
| [knowledge\-work\-plugins](<https://github.com/anthropics/knowledge-work-plugins>) | Explore task\-specific plugins for knowledge\-worker workflows\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested Medium for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/anthropics/knowledge-work-plugins>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |

## CAD &amp; engineering

| Resource | Use case | Access / license | Suggested effort | Notes | Source |
| --- | --- | --- | --- | --- | --- |
| [amaranth](<https://github.com/amaranth-lang/amaranth>) | Describe and test digital circuits using a Python\-based hardware language\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/amaranth-lang/amaranth>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [AnkusDrive](<https://github.com/gchen19/ankusdrive>) | Explore agent\-assisted parametric CAD and mechanical analysis in FreeCAD\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/gchen19/AnkusDrive>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [chisel](<https://github.com/chipsalliance/chisel>) | Describe and verify digital hardware using Scala\-based circuit generation\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/chipsalliance/chisel>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [cocotb](<https://github.com/cocotb/cocotb>) | Build Python verification testbenches for hardware descriptions\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/cocotb/cocotb>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [cq\_gears](<https://github.com/meadiode/cq_gears>) | Generate parametric mechanical gear models using CadQuery\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/meadiode/cq_gears>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [freecad\-mcp](<https://github.com/neka-nat/freecad-mcp>) | Connect supported agents to FreeCAD modeling workflows\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/neka-nat/freecad-mcp>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [freecad\-mcp](<https://github.com/sandraschi/freecad-mcp>) | Explore automating FreeCAD documents, exports and supported simulation workflows\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/sandraschi/freecad-mcp>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [freecad\.gears](<https://github.com/looooo/freecad.gears>) | Explore parametric gear CAD objects inside FreeCAD\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested Medium for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/looooo/freecad.gears>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [grid\-apps](<https://github.com/gridspace/grid-apps>) | Use browser tools for mesh editing and common digital fabrication preparation\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/GridSpace/grid-apps>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [iverilog](<https://github.com/steveicarus/iverilog>) | Compile and simulate Verilog for digital hardware verification\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/steveicarus/iverilog>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [klayout](<https://github.com/klayout/klayout>) | Inspect and edit integrated\-circuit layout files\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/KLayout/klayout>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [librelane](<https://github.com/librelane/librelane>) | Explore infrastructure for ASIC physical implementation workflows\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/librelane/librelane>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [linuxcnc](<https://github.com/linuxcnc/linuxcnc>) | Reference software for computer\-controlled ordinary manufacturing machinery; use vendor safety procedures\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/LinuxCNC/linuxcnc>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [magic](<https://github.com/rtimothyedwards/magic>) | Edit and analyze VLSI layout geometry in open semiconductor workflows\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/RTimothyEdwards/magic>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Multi\-Agent\-CAD](<https://github.com/pan-chera/multi-agent-cad>) | Study a research workflow for agents generating constrained text\-to\-CAD geometry\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/Pan-Chera/Multi-Agent-CAD>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [opencamlib](<https://github.com/aewallin/opencamlib>) | Computer\-aided manufacturing geometry algorithms for ordinary manufacturing software\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/aewallin/opencamlib>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [OpenMill](<https://github.com/charlatanshost/openmill>) | Explore open computer\-aided manufacturing software for normal multi\-axis machining\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/charlatanshost/OpenMill>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [OpenROAD](<https://github.com/the-openroad-project/openroad>) | Explore automated integrated\-circuit physical\-design workflows\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/The-OpenROAD-Project/OpenROAD>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [parablade](<https://github.com/nanand-tud/parablade>) | Parametrize blade geometry for engineering research\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/NAnand-TUD/parablade>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [py\_gearworks](<https://github.com/garrybgoode/py_gearworks>) | Generate gear\-model geometry in Python for ordinary mechanical modeling\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/GarryBGoode/py_gearworks>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [skywater\-pdk](<https://github.com/google/skywater-pdk>) | Use a public semiconductor process design kit in chip\-design education and research\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/google/skywater-pdk>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [solidcraft](<https://github.com/tangency-labs/solidcraft>) | Explore parametric CAD with desktop, web and agent integration interfaces\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/tangency-labs/solidcraft>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [T\-Blade3](<https://github.com/gtsl-uc/t-blade3>) | Explore parametric blade geometry for ordinary turbomachinery research\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/GTSL-UC/T-Blade3>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [turbodesigner](<https://github.com/openorion/turbodesigner>) | Explore engineering\-oriented turbomachinery design software\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/OpenOrion/turbodesigner>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Universal\-G\-Code\-Sender](<https://github.com/winder/universal-g-code-sender>) | Reference an interface for ordinary fabrication controllers; use only verified supported equipment\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested Medium for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/winder/Universal-G-Code-Sender>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [verilator](<https://github.com/verilator/verilator>) | Compile and simulate SystemVerilog designs for hardware verification\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/verilator/verilator>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [xschem](<https://github.com/stefanschippers/xschem>) | Edit electronics schematics and produce compatible simulation netlists\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/StefanSchippers/xschem>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [yosys](<https://github.com/yosyshq/yosys>) | Use digital hardware synthesis and verification in chip\-development workflows\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/YosysHQ/yosys>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |

## Coding agents &amp; skills

| Resource | Use case | Access / license | Suggested effort | Notes | Source |
| --- | --- | --- | --- | --- | --- |
| [Anime Game Builder](<https://github.com/amirmushichge/anime-game-builder>) | Explore an agent\-assisted stylized game build workflow\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Not established from repository metadata; inspect terms | High \(suggested reasoning effort; not benchmarked\) | Original stylized prototype rather than copying franchises or assets\. | [Source 1](<https://github.com/amirmushichge/anime-game-builder>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [autogen](<https://github.com/microsoft/autogen>) | Inspect a legacy multi\-agent framework; check migration guidance before a new deployment\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/microsoft/autogen>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Blender Agent Studio](<https://github.com/ifbars/blender-agent-studio>) | Inspect a packaged agent workflow around Blender tasks\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Study workflow structure before adding another orchestration layer\. | [Source 1](<https://github.com/ifBars/blender-agent-studio>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Claude Animation Base](<https://github.com/johnheibel/claudeanimationbase>) | Study how a coded animation project is scaffolded\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | Medium \(suggested reasoning effort; not benchmarked\) | Reference for original hand\-painted/2D animation production\. | [Source 1](<https://github.com/JohnHeibel/ClaudeAnimationBase>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Claude Animation Skill](<https://github.com/buildwithhanif/claude-animation-skill>) | Reference a reusable animation task recipe for coding agents\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | Medium \(suggested reasoning effort; not benchmarked\) | One simple custom graphic or transition; verify behavior\. | [Source 1](<https://github.com/buildwithhanif/claude-animation-skill>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [claude\-agent\-sdk\-demos](<https://github.com/anthropics/claude-agent-sdk-demos>) | Study example applications built around the Claude agent SDK\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested Medium for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/anthropics/claude-agent-sdk-demos>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Claude\-Code\-Game\-Studios](<https://github.com/donchitos/claude-code-game-studios>) | Explore a multi\-role game production workflow; use a small relevant subset rather than a full agent team by default\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/Donchitos/Claude-Code-Game-Studios>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [cli](<https://github.com/entireio/cli>) | Capture agent collaboration context alongside developer changes using a CLI\. | Public code/link; setup, weights, third\-party accounts, and runtime costs not independently verified\. · MIT | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. | [Source 1](<https://github.com/entireio/cli>) · [Source 2](<https://github.com/entireio/cli/blob/main/README.md>) · [Source 3](<https://github.com/entireio/cli/blob/main/LICENSE>) |
| [code\-migration\-kit\-with\-claude\-code](<https://github.com/anthropics/code-migration-kit-with-claude-code>) | Reference templates for planning and validating substantial code migrations\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/anthropics/code-migration-kit-with-claude-code>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [codebase\-memory\-mcp](<https://github.com/deusdata/codebase-memory-mcp>) | Give agent clients repository navigation context from indexed code\. | Public repository; underlying provider accounts, hosted infrastructure or API usage may cost\. Verify terms first\. · MIT | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. Verify server permission scope and use least\-privilege credentials\. | [Source 1](<https://github.com/DeusData/codebase-memory-mcp>) · [Source 2](<https://github.com/DeusData/codebase-memory-mcp/blob/main/README.md>) · [Source 3](<https://github.com/DeusData/codebase-memory-mcp/blob/main/LICENSE>) |
| [context7](<https://github.com/upstash/context7>) | Fetch current library documentation and code examples for coding\-agent context\. | Public repository; underlying provider accounts, hosted infrastructure or API usage may cost\. Verify terms first\. · MIT | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. Verify server permission scope and use least\-privilege credentials\. | [Source 1](<https://github.com/upstash/context7>) · [Source 2](<https://github.com/upstash/context7/blob/master/README.md>) · [Source 3](<https://github.com/upstash/context7/blob/master/LICENSE>) |
| [cwc\-long\-running\-agents](<https://github.com/anthropics/cwc-long-running-agents>) | Reference examples of designing long\-running agent workflows\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/anthropics/cwc-long-running-agents>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Dream Loop](<https://github.com/achimala/dream-loop>) | Use a review loop around generated visual output\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Compare successive renders; preserve approved scene elements\. | [Source 1](<https://github.com/achimala/dream-loop>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [gitdiagram](<https://github.com/ahmedkhaleel2004/gitdiagram>) | Create architecture diagram views of repositories to support codebase exploration\. | Public code/link; setup, weights, third\-party accounts, and runtime costs not independently verified\. · MIT | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. | [Source 1](<https://github.com/ahmedkhaleel2004/gitdiagram>) · [Source 2](<https://github.com/ahmedkhaleel2004/gitdiagram/blob/main/README.md>) · [Source 3](<https://github.com/ahmedkhaleel2004/gitdiagram/blob/main/LICENSE>) |
| [GitNexus](<https://github.com/abhigyanpatwari/gitnexus>) | Analyze repositories through a code knowledge graph to support navigation and impact reasoning\. | Public code/link; setup, weights, third\-party accounts, and runtime costs not independently verified\. · PolyForm Noncommercial 1\.0\.0 \(source\-available, noncommercial\) | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. Do not assume commercial usage rights\. | [Source 1](<https://github.com/abhigyanpatwari/GitNexus>) · [Source 2](<https://github.com/abhigyanpatwari/GitNexus/blob/main/README.md>) · [Source 3](<https://github.com/abhigyanpatwari/GitNexus/blob/main/LICENSE>) |
| [GPT 3D Skill](<https://github.com/grapeot/gpt_3d_skill>) | Explore a reusable guidance package for agent\-assisted 3D tasks\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Not established from repository metadata; inspect terms | Medium \(suggested reasoning effort; not benchmarked\) | Inspect its actual supported runtime before adopting\. | [Source 1](<https://github.com/grapeot/gpt_3d_skill>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [GSAP Skills](<https://github.com/greensock/gsap-skills>) | Consult GSAP\-specific reusable guidance for timeline and interaction tasks\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | Medium \(suggested reasoning effort; not benchmarked\) | Targeted animated UI implementation\. | [Source 1](<https://github.com/greensock/gsap-skills>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [launch\-your\-agent](<https://github.com/anthropics/launch-your-agent>) | Study a reference workflow for scoping, evaluating and iterating on a hosted agent\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/anthropics/launch-your-agent>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Lottie Motion Design Skill](<https://github.com/lottiefiles/motion-design-skill>) | Consult vector animation guidance for an agent\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | Medium \(suggested reasoning effort; not benchmarked\) | Small original interface motion assets and handoff review\. | [Source 1](<https://github.com/LottieFiles/motion-design-skill>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Motion AI Kit](<https://github.com/motiondivision/ai-kit>) | Consult Motion\-specific agent tools and workflow guidance\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Not established from repository metadata; inspect terms | Medium \(suggested reasoning effort; not benchmarked\) | Implement a single UI transition with predictable behavior\. | [Source 1](<https://github.com/motiondivision/ai-kit>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [OpenAI: Building games with Astra](<https://developers.openai.com/blog/how-to-build-games-with-astra>) | Study an official browser\-world build, dynamic terrain and reproducible traversal tests\. | Public official article · Article, not code license | Medium \(suggested reasoning effort; not benchmarked\) | Use as technical workflow guidance rather than downloading assets\. | [Source 1](<https://developers.openai.com/blog/how-to-build-games-with-astra>) |
| [OpenAI: Little Ritual](<https://developers.openai.com/showcase/little-ritual>) | Study a compact cozy 3D game with editable models, an activity loop and review\. | Public official showcase · Not a code or asset license | Medium \(suggested reasoning effort; not benchmarked\) | Reference modular 3D production and small repeated play loop\. | [Source 1](<https://developers.openai.com/showcase/little-ritual>) |
| [OpenAI: Stop\-Motion Desk](<https://developers.openai.com/showcase/stop-motion-desk>) | Reference an editable posing stage and timeline for browser animation\. | Public official showcase · Not a code or asset license | Medium \(suggested reasoning effort; not benchmarked\) | Study UI patterns around repeatable original character posing\. | [Source 1](<https://developers.openai.com/showcase/stop-motion-desk>) |
| [OpenAI: Strata](<https://developers.openai.com/showcase/strata>) | Study a cinematic 3D sequence across different scales\. | Public official showcase · No assets or code license inferred | Medium \(suggested reasoning effort; not benchmarked\) | Reference camera motion and continuity for original film projects\. | [Source 1](<https://developers.openai.com/showcase/strata>) |
| [OpenAI: The Little Door](<https://developers.openai.com/showcase/the-little-door>) | Study a code\-authored cinematic scene, timing and camera weight\. | Public official showcase · Not a code or asset license | Medium \(suggested reasoning effort; not benchmarked\) | Reference editing and motion\-review principles\. | [Source 1](<https://developers.openai.com/showcase/the-little-door>) |
| [Remotion Skills](<https://github.com/remotion-dev/skills>) | Use vendor\-authored agent instructions for Remotion compositing\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Not established from repository metadata; inspect terms | Medium \(suggested reasoning effort; not benchmarked\) | A specific composition/render task; avoid redundant generic prompts\. | [Source 1](<https://github.com/remotion-dev/skills>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [repomix](<https://github.com/yamadashy/repomix>) | Package repository content into a compact LLM\-readable artifact; filter sensitive paths\. | Public code/link; setup, weights, third\-party accounts, and runtime costs not independently verified\. · MIT | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. | [Source 1](<https://github.com/yamadashy/repomix>) · [Source 2](<https://github.com/yamadashy/repomix/blob/main/README.md>) · [Source 3](<https://github.com/yamadashy/repomix/blob/main/LICENSE>) |
| [Scrapling](<https://github.com/d4vinci/scrapling>) | Build structured web data extraction pipelines; obey site permission and limits\. | Public code/link; setup, weights, third\-party accounts, and runtime costs not independently verified\. · BSD\-3\-Clause | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. | [Source 1](<https://github.com/D4Vinci/Scrapling>) · [Source 2](<https://github.com/D4Vinci/Scrapling/blob/main/README.md>) · [Source 3](<https://github.com/D4Vinci/Scrapling/blob/main/LICENSE>) |
| [single\-agent\-loop\-kit](<https://github.com/anthropics/single-agent-loop-kit>) | Reference implementation for a bounded single\-agent loop\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/anthropics/single-agent-loop-kit>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [skills](<https://github.com/scenario-labs/skills>) | Explore agent instructions for selecting and using Scenario media generation tools\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/scenario-labs/skills>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [starter\-applets](<https://github.com/google-gemini/starter-applets>) | Study example applets for integrating Google AI Studio workflows\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested Medium for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/google-gemini/starter-applets>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |

## Data, science &amp; visualization

| Resource | Use case | Access / license | Suggested effort | Notes | Source |
| --- | --- | --- | --- | --- | --- |
| [CalculiX](<https://github.com/dhondtguido/calculix>) | Analyze structural simulation problems with a finite element solver\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/Dhondtguido/CalculiX>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [CIMdes](<https://github.com/msaisiddhartha/cimdes>) | Academic engineering software for centrifugal compressor analysis\. | Public source; computing and maintenance requirements not reviewed\. · GPL\-2\.0\-or\-later per repository license text\. | Suggested High for interpreting academic engineering software; not a benchmark\. | Legacy research code; modern compatibility and current maintenance unverified\. | [Source 1](<https://github.com/msaisiddhartha/CIMdes>) · [Source 2](<https://etd.ohiolink.edu/acprod/odb_etd/r/etd/search/10?clear=10&p10_accession_num=ucin1553517075653458>) · [Source 3](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [claudes\-c\-compiler](<https://github.com/anthropics/claudes-c-compiler>) | Study the architecture and testing of an AI\-produced educational compiler\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/anthropics/claudes-c-compiler>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [cognee](<https://github.com/topoteretes/cognee>) | Create memory/knowledge graph structures for retrieving contextual information\. | Public code/link; setup, weights, third\-party accounts, and runtime costs not independently verified\. · Apache\-2\.0 | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. | [Source 1](<https://github.com/topoteretes/cognee>) · [Source 2](<https://github.com/topoteretes/cognee/blob/main/README.md>) · [Source 3](<https://github.com/topoteretes/cognee/blob/main/LICENSE>) |
| [elmerfem](<https://github.com/elmercsc/elmerfem>) | Use a multiphysics finite element solver for scientific simulations\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/ElmerCSC/elmerfem>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [excel\-mcp\-server](<https://github.com/haris-musa/excel-mcp-server>) | Integrate spreadsheet reads and operations into MCP\-compatible workflows\. | Public repository; underlying provider accounts, hosted infrastructure or API usage may cost\. Verify terms first\. · MIT | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. Verify server permission scope and use least\-privilege credentials\. | [Source 1](<https://github.com/haris-musa/excel-mcp-server>) · [Source 2](<https://github.com/haris-musa/excel-mcp-server/blob/main/README.md>) · [Source 3](<https://github.com/haris-musa/excel-mcp-server/blob/main/LICENSE>) |
| [mcp](<https://github.com/supabase/mcp>) | Access Supabase database and project tooling through MCP\. | Public repository; underlying provider accounts, hosted infrastructure or API usage may cost\. Verify terms first\. · Apache\-2\.0 | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. Verify server permission scope and use least\-privilege credentials\. | [Source 1](<https://github.com/supabase/mcp>) · [Source 2](<https://github.com/supabase/mcp/blob/main/README.md>) · [Source 3](<https://github.com/supabase/mcp/blob/main/LICENSE>) |
| [mcp\-redis](<https://github.com/redis/mcp-redis>) | Expose Redis data tools to MCP clients; restrict write access\. | Public repository; underlying provider accounts, hosted infrastructure or API usage may cost\. Verify terms first\. · MIT | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. Verify server permission scope and use least\-privilege credentials\. | [Source 1](<https://github.com/redis/mcp-redis>) · [Source 2](<https://github.com/redis/mcp-redis/blob/main/README.md>) · [Source 3](<https://github.com/redis/mcp-redis/blob/main/LICENSE>) |
| [mcp\-server\-neon](<https://github.com/neondatabase/mcp-server-neon>) | Use Neon database tools in an agent workflow; platform usage may cost\. | Public repository; underlying provider accounts, hosted infrastructure or API usage may cost\. Verify terms first\. · MIT | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. Verify server permission scope and use least\-privilege credentials\. | [Source 1](<https://github.com/neondatabase/mcp-server-neon>) · [Source 2](<https://github.com/neondatabase/mcp-server-neon/blob/main/README.md>) · [Source 3](<https://github.com/neondatabase/mcp-server-neon/blob/main/LICENSE>) |
| [mongodb\-mcp\-server](<https://github.com/mongodb-js/mongodb-mcp-server>) | Connect MCP agents to MongoDB database context and operations with scoped credentials\. | Public repository; underlying provider accounts, hosted infrastructure or API usage may cost\. Verify terms first\. · Apache\-2\.0 | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. Verify server permission scope and use least\-privilege credentials\. | [Source 1](<https://github.com/mongodb-js/mongodb-mcp-server>) · [Source 2](<https://github.com/mongodb-js/mongodb-mcp-server/blob/main/README.md>) · [Source 3](<https://github.com/mongodb-js/mongodb-mcp-server/blob/main/LICENSE>) |
| [OpenFOAM\-dev](<https://github.com/openfoam/openfoam-dev>) | Study development versions of an open computational fluid dynamics solver\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/OpenFOAM/OpenFOAM-dev>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [OpenViking](<https://github.com/volcengine/openviking>) | Store and retrieve structured agent context via a layered context system\. | Public code/link; setup, weights, third\-party accounts, and runtime costs not independently verified\. · AGPL\-3\.0 \(read terms\) | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. | [Source 1](<https://github.com/volcengine/OpenViking>) · [Source 2](<https://github.com/volcengine/OpenViking/blob/main/README.md>) · [Source 3](<https://github.com/volcengine/OpenViking/blob/main/LICENSE>) |
| [SU2](<https://github.com/su2code/su2>) | Use an open multiphysics simulation suite in research and engineering\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/su2code/SU2>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [supervision](<https://github.com/roboflow/supervision>) | Visualize and process computer\-vision predictions for analysis and prototyping\. | Public code/link; setup, weights, third\-party accounts, and runtime costs not independently verified\. · MIT | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. | [Source 1](<https://github.com/roboflow/supervision>) · [Source 2](<https://github.com/roboflow/supervision/blob/develop/README.md>) · [Source 3](<https://github.com/roboflow/supervision/blob/develop/LICENSE.md>) |
| [table](<https://github.com/tanstack/table>) | Build highly configurable tables and data inspection interfaces\. | Public code/link; setup, weights, third\-party accounts, and runtime costs not independently verified\. · MIT | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. | [Source 1](<https://github.com/TanStack/table>) · [Source 2](<https://github.com/TanStack/table/blob/main/README.md>) · [Source 3](<https://github.com/TanStack/table/blob/main/LICENSE>) |
| [trackers](<https://github.com/roboflow/trackers>) | Compare object tracking implementations on authorized footage\. | Public code/link; setup, weights, third\-party accounts, and runtime costs not independently verified\. · Apache\-2\.0 | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. | [Source 1](<https://github.com/roboflow/trackers>) · [Source 2](<https://github.com/roboflow/trackers/blob/develop/README.md>) · [Source 3](<https://github.com/roboflow/trackers/blob/develop/LICENSE>) |

## Deployment &amp; operations

| Resource | Use case | Access / license | Suggested effort | Notes | Source |
| --- | --- | --- | --- | --- | --- |
| [mcp\-grafana](<https://github.com/grafana/mcp-grafana>) | Connect an AI agent to Grafana dashboards and monitoring data\. | Public repository; underlying provider accounts, hosted infrastructure or API usage may cost\. Verify terms first\. · Apache\-2\.0 | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. Verify server permission scope and use least\-privilege credentials\. | [Source 1](<https://github.com/grafana/mcp-grafana>) · [Source 2](<https://github.com/grafana/mcp-grafana/blob/main/README.md>) · [Source 3](<https://github.com/grafana/mcp-grafana/blob/main/LICENSE>) |
| [netlify\-mcp](<https://github.com/netlify/netlify-mcp>) | Access Netlify site/deployment tooling through MCP\. | Public repository; underlying provider accounts, hosted infrastructure or API usage may cost\. Verify terms first\. · Unknown; not independently verified | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. Verify server permission scope and use least\-privilege credentials\. | [Source 1](<https://github.com/netlify/netlify-mcp>) · [Source 2](<https://github.com/netlify/netlify-mcp/blob/main/README.md>) |

## Documents, PDF &amp; OCR

| Resource | Use case | Access / license | Suggested effort | Notes | Source |
| --- | --- | --- | --- | --- | --- |
| [mcp\-obsidian](<https://github.com/markuspfundstein/mcp-obsidian>) | Expose local Obsidian knowledge operations to an MCP\-compatible client\. | Public repository; underlying provider accounts, hosted infrastructure or API usage may cost\. Verify terms first\. · MIT | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. Verify server permission scope and use least\-privilege credentials\. | [Source 1](<https://github.com/MarkusPfundstein/mcp-obsidian>) · [Source 2](<https://github.com/MarkusPfundstein/mcp-obsidian/blob/main/README.md>) · [Source 3](<https://github.com/MarkusPfundstein/mcp-obsidian/blob/main/LICENSE>) |

## Games, shaders &amp; graphics

| Resource | Use case | Access / license | Suggested effort | Notes | Source |
| --- | --- | --- | --- | --- | --- |
| [Agent Demos](<https://github.com/rezait00/agent-demos>) | Explore the author's sample agent\-built demonstrations\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Not established from repository metadata; inspect terms | Medium \(suggested reasoning effort; not benchmarked\) | Test only clearly licensed examples in disposable projects\. | [Source 1](<https://github.com/RezAIT00/agent-demos>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Astra Case Studies](<https://github.com/flowith-ai/awesome-gpt-6.3-astra>) | Discover documented model usage across creative tasks\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · CC0\-1\.0 | Medium \(suggested reasoning effort; not benchmarked\) | Compare cases and select actual playable results, not publicity alone\. | [Source 1](<https://github.com/flowith-ai/awesome-gpt-6.3-astra>) |
| [astra\-3d\-studio](<https://github.com/0xcodez/astra-3d-studio>) | Agent\-oriented 3D scene production references for several rendering engines\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/0xCodez/astra-3d-studio>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Awesome 3D Skills](<https://github.com/zhuyansen/awesome-3d-skills>) | Find agent\-oriented 3D workflows and integration resources\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Not established from repository metadata; inspect terms | Medium \(suggested reasoning effort; not benchmarked\) | Select only a narrowly relevant tool and test it\. | [Source 1](<https://github.com/zhuyansen/awesome-3d-skills>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Awesome AI Motion](<https://github.com/guanmo-ai/awesome-ai-motion>) | Discover motion design tools and agent\-led examples\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Not established from repository metadata; inspect terms | Medium \(suggested reasoning effort; not benchmarked\) | Reference discovery rather than a runnable production engine\. | [Source 1](<https://github.com/guanmo-ai/awesome-ai-motion>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Awesome Claude Design Skills](<https://github.com/zhuyansen/awesome-claude-design-skills>) | Discover design\-related agent skills and examples\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Not established from repository metadata; inspect terms | Medium \(suggested reasoning effort; not benchmarked\) | Reference for specific UI task; Codex compatibility not guaranteed\. | [Source 1](<https://github.com/zhuyansen/awesome-claude-design-skills>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Awesome Design MD](<https://github.com/voltagent/awesome-design-md>) | Discover examples of design\-system documentation for agent work\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | Medium \(suggested reasoning effort; not benchmarked\) | Use a design reference pattern, not bundled protected artwork\. | [Source 1](<https://github.com/VoltAgent/awesome-design-md>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Awesome GPT 6\.3 Astra](<https://github.com/coolbat/awesome-gpt-6-3-astra>) | Find public Astra projects and demo links\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · CC0\-1\.0 | Medium \(suggested reasoning effort; not benchmarked\) | Discovery only, not an official OpenAI SDK\. | [Source 1](<https://github.com/coolbat/awesome-gpt-6-3-astra>) |
| [Battle of Austerlitz Film](<https://github.com/winterarc21/battle-of-austerlitz-film>) | Study a code\-authored film project's structure\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Not established from repository metadata; inspect terms | Medium \(suggested reasoning effort; not benchmarked\) | Production reference only; reuse assets only with explicit rights\. | [Source 1](<https://github.com/WinterArc21/Battle-of-Austerlitz-Film>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Bullet Physics](<https://github.com/bulletphysics/bullet3>) | Explore rigid\-body and collision physics in virtual worlds\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Not established from repository metadata; inspect terms | High \(suggested reasoning effort; not benchmarked\) | Choose if target runtime and project needs match\. | [Source 1](<https://github.com/bulletphysics/bullet3>) |
| [cannon\-es](<https://github.com/pmndrs/cannon-es>) | Simulate rigid\-body physics in JavaScript\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Small browser scene physics and collision behaviors\. | [Source 1](<https://github.com/pmndrs/cannon-es>) |
| [Claude video workflows](<https://github.com/athemeroy/awesome-claude-5-5-videos>) | Discover examples of agent\-built videos\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · CC\-BY\-4\.0 | Medium \(suggested reasoning effort; not benchmarked\) | Use cited examples as research, not as licensed footage\. | [Source 1](<https://github.com/athemeroy/awesome-claude-5-5-videos>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Descenso](<https://kalaanakonda.github.io/descenso>) | Reference a snow\-level browser game posted by its creator\. | Public page linked by creator; direct play not tested · No source or asset license inferred | Medium \(suggested reasoning effort; not benchmarked\) | Game jam scale and winter atmosphere inspiration\. | [Source 1](<https://kalaanakonda.github.io/descenso>) |
| [Downhill MTB: Skyline Ridge](<https://tinygamer.io/game/downhill-mtb-skyline-ridge>) | Reference browser trail riding built with Three\.js, according to its creator\. | Original post links public playable URL; direct load unavailable · No source or asset license inferred | Medium \(suggested reasoning effort; not benchmarked\) | Later mountain biking scene reference\. | [Source 1](<https://tinygamer.io/game/downhill-mtb-skyline-ridge>) |
| [Drei](<https://github.com/pmndrs/drei>) | Use scene and control helpers for React Three Fiber\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | Medium \(suggested reasoning effort; not benchmarked\) | Accelerate scene setup only in compatible React projects\. | [Source 1](<https://github.com/pmndrs/drei>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [FangEngine](<https://github.com/amir-bk/fangengine>) | Explore a compact Rattle game\-engine implementation\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Study engine choices without switching a working renderer\. | [Source 1](<https://github.com/Amir-BK/FangEngine>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Filament](<https://github.com/google/filament>) | Study a physically based rendering engine and material system\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Apache\-2\.0 | Extra High \(suggested reasoning effort; not benchmarked\) | Rendering architecture and material validation experiments\. | [Source 1](<https://github.com/google/filament>) |
| [GameDev MCP Server](<https://github.com/ivanmurzak/gamedev-mcp-server>) | Study common agent integration infrastructure for game development\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Apache\-2\.0 | High \(suggested reasoning effort; not benchmarked\) | Choose only supported engine and scoped tool access\. | [Source 1](<https://github.com/IvanMurzak/GameDev-MCP-Server>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [genex\-desktop](<https://github.com/genex-games/genex-desktop>) | Explore an AI\-assisted game creation application spanning several engine workflows\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/genex-games/genex-desktop>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Godot Demo Projects](<https://github.com/godotengine/godot-demo-projects>) | Inspect official small demonstration projects for engine features\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | Medium \(suggested reasoning effort; not benchmarked\) | Reproduce one engine technique before integrating into a larger game\. | [Source 1](<https://github.com/godotengine/godot-demo-projects>) |
| [Godot MCP](<https://github.com/satelliteoflove/godot-mcp>) | Connect a compatible agent to Godot tools\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Inspect and edit a test project through supported editor operations\. | [Source 1](<https://github.com/satelliteoflove/godot-mcp>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Godot MCP \(tugcantopaloglu\)](<https://github.com/tugcantopaloglu/godot-mcp>) | Inspect an independent Godot bridge implementation\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Check supported editor version and command scope\. | [Source 1](<https://github.com/tugcantopaloglu/godot-mcp>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Godot MCP Runtime](<https://github.com/erodenn/godot-mcp-runtime>) | Connect agent workflow to a running Godot game for inspection\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Reproduce runtime test scenes on a compatible build\. | [Source 1](<https://github.com/Erodenn/godot-mcp-runtime>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [GPUWeb](<https://github.com/gpuweb/gpuweb>) | Consult open WebGPU specifications and discussions\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Not established from repository metadata; inspect terms | High \(suggested reasoning effort; not benchmarked\) | Verify behavior against specification before implementing a renderer workaround\. | [Source 1](<https://github.com/gpuweb/gpuweb>) |
| [Jolt Physics](<https://github.com/jrouwe/joltphysics>) | Use an integrated physics library for complex virtual scenes\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Compare collisions and character physics in a benchmark scene\. | [Source 1](<https://github.com/jrouwe/JoltPhysics>) |
| [Lygia](<https://github.com/patriciogonzalezvivo/lygia>) | Reuse a modular collection of shader functions\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Not established from repository metadata; inspect terms | High \(suggested reasoning effort; not benchmarked\) | Procedural noise, patterns, filters and math for targeted shader changes\. | [Source 1](<https://github.com/patriciogonzalezvivo/lygia>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [modly](<https://github.com/lightningpixel/modly>) | Explore GPU\-local 3D asset generation from text or images\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/lightningpixel/modly>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Nakama](<https://github.com/heroiclabs/nakama>) | Add multiplayer, matchmaking and other game backend facilities\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Apache\-2\.0 | High \(suggested reasoning effort; not benchmarked\) | Only after core local gameplay is ready; server hosting may cost\. | [Source 1](<https://github.com/heroiclabs/nakama>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Open 3D Skills](<https://github.com/moh4696/open-3d-skills>) | Find task\-specific 3D web and interaction agent skills\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | Medium \(suggested reasoning effort; not benchmarked\) | Discover guidance for a known technical blocker\. | [Source 1](<https://github.com/Moh4696/open-3d-skills>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [OpenAI: Games showcase](<https://developers.openai.com/showcase/games>) | Find public game demos and initial creative prompts\. | Public showcase · Not a shared license for listed games | Medium \(suggested reasoning effort; not benchmarked\) | Pick one comparable mechanic or presentation reference\. | [Source 1](<https://developers.openai.com/showcase/games>) |
| [OpenAI: Video showcase](<https://developers.openai.com/showcase/videos>) | Find short film examples and scene\-development guidance\. | Public showcase · Not permission to reuse films or music | Medium \(suggested reasoning effort; not benchmarked\) | Reference cinematography and iteration technique\. | [Source 1](<https://developers.openai.com/showcase/videos>) |
| [PDoomVideo](<https://github.com/johnheibel/pdoomvideo>) | Study a coded video project as a production example\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Not established from repository metadata; inspect terms | Medium \(suggested reasoning effort; not benchmarked\) | Review project organization; not a license to reuse visuals\. | [Source 1](<https://github.com/JohnHeibel/PDoomVideo>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Phaser](<https://github.com/phaserjs/phaser>) | Develop playable 2D browser games with engine support\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | Medium \(suggested reasoning effort; not benchmarked\) | Lightweight educational games and minigames\. | [Source 1](<https://github.com/phaserjs/phaser>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [PixiJS](<https://github.com/pixijs/pixijs>) | Render accelerated 2D graphics for web experiences\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Sprite effects, HUD graphics and browser game UI\. | [Source 1](<https://github.com/pixijs/pixijs>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [PlayCanvas Engine](<https://github.com/playcanvas/engine>) | Build real\-time browser games with an engine\-level entity system\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Evaluate greenfield web scenes and renderer alternatives\. | [Source 1](<https://github.com/playcanvas/engine>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Postprocessing](<https://github.com/pmndrs/postprocessing>) | Apply WebGL image effects such as bloom and ambient occlusion\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Zlib | High \(suggested reasoning effort; not benchmarked\) | Subtle visual finishing; measure mobile GPU cost\. | [Source 1](<https://github.com/pmndrs/postprocessing>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Rapier](<https://github.com/dimforge/rapier>) | Add rigid\-body physics, collisions and joints across runtimes\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Apache\-2\.0 | High \(suggested reasoning effort; not benchmarked\) | Ground contact, vehicle and character interactions; verify physics at target FPS\. | [Source 1](<https://github.com/dimforge/rapier>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Recast Navigation](<https://github.com/recastnavigation/recastnavigation>) | Generate navigation meshes and support pathfinding over level geometry\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Zlib | High \(suggested reasoning effort; not benchmarked\) | NPC and agent movement where local navigation is required\. | [Source 1](<https://github.com/recastnavigation/recastnavigation>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Silvex](<https://github.com/zidhuship/silvex>) | Explore a desktop game\-launcher development project\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · GPL\-3\.0 | Medium \(suggested reasoning effort; not benchmarked\) | Study launcher and distribution UI, not game graphics itself\. | [Source 1](<https://github.com/zidhuship/silvex>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Subway Game](<https://github.com/avenoxai/subway-game>) | Inspect the architecture of an existing game demo\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | Medium \(suggested reasoning effort; not benchmarked\) | Study one mechanic or loop in a disposable clone\. | [Source 1](<https://github.com/avenoxai/subway-game>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [thebookofshaders](<https://github.com/patriciogonzalezvivo/thebookofshaders>) | Learn shader programming with interactive educational examples\. | Public code/link; setup, weights, third\-party accounts, and runtime costs not independently verified\. · All rights reserved \(link\-only educational reference; no copying or redistribution\) | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. Learn by reading the linked original only; no republished course text or assets\. | [Source 1](<https://github.com/patriciogonzalezvivo/thebookofshaders>) · [Source 2](<https://github.com/patriciogonzalezvivo/thebookofshaders/blob/master/README.md>) · [Source 3](<https://github.com/patriciogonzalezvivo/thebookofshaders/blob/master/LICENSE>) |
| [Three CustomShaderMaterial](<https://github.com/farazzshaikh/three-customshadermaterial>) | Extend standard Three\.js material shaders without starting every material anew\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Special surfaces, local lighting experiments and shader upgrades\. | [Source 1](<https://github.com/FarazzShaikh/THREE-CustomShaderMaterial>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Three GPU Path Tracer](<https://github.com/gkjohnson/three-gpu-pathtracer>) | Use path\-traced Three\.js renders to study lighting and reflections\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | Extra High \(suggested reasoning effort; not benchmarked\) | Offline/reference render comparison rather than assuming realtime viability\. | [Source 1](<https://github.com/gkjohnson/three-gpu-pathtracer>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Three Standard Library](<https://github.com/pmndrs/three-stdlib>) | Use standalone Three\.js utilities and addons in compatible projects\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | Medium \(suggested reasoning effort; not benchmarked\) | Add focused loaders and scene helpers; check version compatibility\. | [Source 1](<https://github.com/pmndrs/three-stdlib>) |
| [Three\.js DevTools MCP](<https://github.com/dmitriygolub/threejs-devtools-mcp>) | Explore live Three\.js inspection and agent\-driven scene changes\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Visual tuning without recompiling every artistic experiment\. | [Source 1](<https://github.com/DmitriyGolub/threejs-devtools-mcp>) |
| [Three\.Quarks](<https://github.com/alchemist0823/three.quarks>) | Add GPU\-friendly particle systems to Three\.js scenes\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Weather, water spray and dust; test frame cost\. | [Source 1](<https://github.com/Alchemist0823/three.quarks>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Threlte](<https://github.com/threlte/threlte>) | Use Three\.js through Svelte's component runtime\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Only choose for Svelte\-based scene projects\. | [Source 1](<https://github.com/threlte/threlte>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Treeline Downhill](<https://lch-games.itch.io/treeline-downhill>) | Reference trail readability, speed, weather and camera settings in a mountain biking game\. | Free browser game per creator page · No source or asset rights inferred | Medium \(suggested reasoning effort; not benchmarked\) | Observe rider control and one scenic course; no copying assets\. | [Source 1](<https://lch-games.itch.io/treeline-downhill>) |
| [TresJS](<https://github.com/tresjs/tres>) | Use Three\.js with Vue's scene components\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Only relevant if the surrounding browser app uses Vue\. | [Source 1](<https://github.com/Tresjs/tres>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Unity MCP](<https://github.com/coplaydev/unity-mcp>) | Connect an agent to Unity editor operations\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Existing Unity scene automation; inspect available tools and test copy first\. | [Source 1](<https://github.com/CoplayDev/unity-mcp>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Unreal MCP](<https://github.com/chir24/unreal_mcp>) | Bridge agent operations with an Unreal editor project\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Use on a test project and check engine version and access scope\. | [Source 1](<https://github.com/ChiR24/Unreal_mcp>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [WebGL Specification](<https://github.com/khronosgroup/webgl>) | Consult graphics API specifications and conformance resources\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Debug graphics compatibility issues with documented behavior\. | [Source 1](<https://github.com/KhronosGroup/WebGL>) |
| [WebGL\-Fluid\-Simulation](<https://github.com/paveldogreat/webgl-fluid-simulation>) | Study an interactive fluid visualization implemented for the web\. | Public code/link; setup, weights, third\-party accounts, and runtime costs not independently verified\. · MIT | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. | [Source 1](<https://github.com/PavelDoGreat/WebGL-Fluid-Simulation>) · [Source 2](<https://github.com/PavelDoGreat/WebGL-Fluid-Simulation/blob/master/README.md>) · [Source 3](<https://github.com/PavelDoGreat/WebGL-Fluid-Simulation/blob/master/LICENSE>) |
| [WebGPU Samples](<https://github.com/webgpu/webgpu-samples>) | Study small working WebGPU examples from a public sample suite\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · BSD\-3\-Clause | High \(suggested reasoning effort; not benchmarked\) | Diagnose one specific GPU render technique at a time\. | [Source 1](<https://github.com/webgpu/webgpu-samples>) |
| [Working History](<https://github.com/gokayfem/working-history>) | Inspect a code\-driven short\-film studio workflow and source examples\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | Medium \(suggested reasoning effort; not benchmarked\) | Learn repeatable assembly and rendering discipline\. | [Source 1](<https://github.com/gokayfem/working-history>) |

## Image generation &amp; design

| Resource | Use case | Access / license | Suggested effort | Notes | Source |
| --- | --- | --- | --- | --- | --- |
| [Agent Sprite Forge](<https://github.com/0x0funky/agent-sprite-forge>) | Generate and organize sprite sheets for a game prototype\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Prototype original sprite sets; inspect cell dimensions and consistency\. | [Source 1](<https://github.com/0x0funky/agent-sprite-forge>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [AniDoc](<https://github.com/robbyant-research/anidoc>) | Explore guided animation appearance from drawings in research code\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · Apache\-2\.0 | Extra High \(suggested reasoning effort; not benchmarked\) | Test one original character motion after checking model terms\. | [Source 1](<https://github.com/robbyant-research/AniDoc>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [AnimateDiff](<https://github.com/guoyww/animatediff>) | Explore image\-model\-derived animated sequences\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · Apache\-2\.0 | High \(suggested reasoning effort; not benchmarked\) | Original short concepts only after checking GPU, model and checkpoint rights\. | [Source 1](<https://github.com/guoyww/AnimateDiff>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Anime\.js](<https://github.com/juliangarnier/anime>) | Control SVG, CSS and JavaScript\-driven animations in the browser\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | Medium \(suggested reasoning effort; not benchmarked\) | Micro\-interactions, icons and short interface reveals\. | [Source 1](<https://github.com/juliangarnier/anime>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Blender Anything](<https://github.com/tielixir/blender-anything>) | Explore workflows to reconstruct or create editable Blender scenes\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Small reference\-driven environment study; validate geometry\. | [Source 1](<https://github.com/TiElixir/blender-anything>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [bubbletea](<https://github.com/charmbracelet/bubbletea>) | Build interactive terminal applications in Go\. | Public code/link; setup, weights, third\-party accounts, and runtime costs not independently verified\. · MIT | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. | [Source 1](<https://github.com/charmbracelet/bubbletea>) · [Source 2](<https://github.com/charmbracelet/bubbletea/blob/main/README.md>) · [Source 3](<https://github.com/charmbracelet/bubbletea/blob/main/LICENSE>) |
| [ComfyUI 3D Pack](<https://github.com/mrforexample/comfyui-3d-pack>) | Experiment with 3D\-model\-related nodes for ComfyUI\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · MIT | Extra High \(suggested reasoning effort; not benchmarked\) | Compare outputs in an isolated graph; check backend and GPU requirements\. | [Source 1](<https://github.com/MrForExample/ComfyUI-3D-Pack>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [ControlNet](<https://github.com/lllyasviel/controlnet>) | Control generative image composition with reference edges or pose signals\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · Apache\-2\.0 | High \(suggested reasoning effort; not benchmarked\) | Original artwork with rights\-cleared references and compatible weights\. | [Source 1](<https://github.com/lllyasviel/ControlNet>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Craft](<https://github.com/diego3g/craft>) | Explore an agent\-oriented product\-design workflow\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Not established from repository metadata; inspect terms | Medium \(suggested reasoning effort; not benchmarked\) | Shape a small interface brief or component critique\. | [Source 1](<https://github.com/diego3g/craft>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Figma MCP Server Guide](<https://github.com/figma/mcp-server-guide>) | Reference the official Figma MCP setup and usage guidance\. | Public guide; Figma account and plan restrictions apply to MCP usage\. · Not established from repository metadata; inspect terms | Medium \(suggested reasoning effort; not benchmarked\) | Design\-to\-code workflows; service/account limits depend on Figma plan\. | [Source 1](<https://github.com/figma/mcp-server-guide>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [GSAP](<https://github.com/greensock/gsap>) | Coordinate advanced browser animation sequences by code\. | Public code and current GSAP terms; confirm use\-case eligibility\. · Not established from repository metadata; inspect terms | Medium \(suggested reasoning effort; not benchmarked\) | UI, transitions and cinematic motion; consult current usage terms\. | [Source 1](<https://github.com/greensock/GSAP>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [headlessui](<https://github.com/tailwindlabs/headlessui>) | Build accessible, unstyled UI components that fit custom designs\. | Public code/link; setup, weights, third\-party accounts, and runtime costs not independently verified\. · MIT | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. | [Source 1](<https://github.com/tailwindlabs/headlessui>) · [Source 2](<https://github.com/tailwindlabs/headlessui/blob/main/README.md>) · [Source 3](<https://github.com/tailwindlabs/headlessui/blob/main/LICENSE>) |
| [Iconify](<https://github.com/iconify/iconify>) | Work with icon tooling spanning multiple icon collections\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | Medium \(suggested reasoning effort; not benchmarked\) | Find an appropriate icon set; each collection has separate license terms\. | [Source 1](<https://github.com/iconify/iconify>) |
| [Image to Sculpt](<https://github.com/gokayfem/image-to-sculpt>) | Experiment with iterative image\-matched editable 3D sculpts\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Prop asset iteration and camera\-matched comparison\. | [Source 1](<https://github.com/gokayfem/image-to-sculpt>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [img2threejs](<https://github.com/img2threejs/img2threejs>) | Explore rebuilding a reference image as editable procedural Three\.js geometry\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · Apache\-2\.0 | High \(suggested reasoning effort; not benchmarked\) | Small asset design tests; compare generated code and geometry fidelity\. | [Source 1](<https://github.com/img2threejs/img2threejs>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Krita](<https://github.com/kde/krita>) | Paint and animate layered illustrations in a dedicated editor\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · GPL\-3\.0 | Medium \(suggested reasoning effort; not benchmarked\) | Original storyboards, textures and painted backgrounds\. | [Source 1](<https://github.com/KDE/krita>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) · [Source 3](<https://krita.org/en/download>) |
| ↳ Krita | Free local use: yes — Developer identifies free/open source application and direct installer\. ([Evidence 1](<https://krita.org/en/download>)); Mac compatibility: yes — Official macOS installer and OS requirements listed\. ([Evidence 1](<https://krita.org/en/download>)) | | | | |
| [Lenis](<https://github.com/darkroomengineering/lenis>) | Implement fluid document scrolling in a browser\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | Medium \(suggested reasoning effort; not benchmarked\) | Landing\-page polish with reduced\-motion support and no gameplay dependency\. | [Source 1](<https://github.com/darkroomengineering/lenis>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Lottie Web](<https://github.com/airbnb/lottie-web>) | Display compatible vector animations in a web interface\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | Medium \(suggested reasoning effort; not benchmarked\) | Lightweight splash screens, menu flourishes and animated UI icons\. | [Source 1](<https://github.com/airbnb/lottie-web>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Lucide](<https://github.com/lucide-icons/lucide>) | Use a coherent open icon set with consistent stroke and visual weight\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Not established from repository metadata; inspect terms | Medium \(suggested reasoning effort; not benchmarked\) | Minimalist HUD and application controls\. | [Source 1](<https://github.com/lucide-icons/lucide>) |
| [MengTo Skills](<https://github.com/mengto/skills>) | Browse reusable agent design and creation instructions\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | Medium \(suggested reasoning effort; not benchmarked\) | Pick a specific visual\-design skill, not the entire bundle\. | [Source 1](<https://github.com/MengTo/Skills>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [MoGe](<https://github.com/microsoft/moge>) | Research recovering image geometry and depth from RGB input\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · Not established from repository metadata; inspect terms | Extra High \(suggested reasoning effort; not benchmarked\) | Environment previsualization; independently validate metric accuracy\. | [Source 1](<https://github.com/microsoft/MoGe>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Motion](<https://github.com/motiondivision/motion>) | Animate React or web UI through declarative transitions\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | Medium \(suggested reasoning effort; not benchmarked\) | Smooth menu and panel state changes with accessibility review\. | [Source 1](<https://github.com/motiondivision/motion>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [OpenToonz](<https://github.com/opentoonz/opentoonz>) | Create and composite traditional 2D animation assets\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Not established from repository metadata; inspect terms | High \(suggested reasoning effort; not benchmarked\) | Original frame\-by\-frame character work and backgrounds\. | [Source 1](<https://github.com/opentoonz/opentoonz>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [PartCrafter](<https://github.com/wgsxm/partcrafter>) | Generate a 3D object with separately addressable parts\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · MIT | Extra High \(suggested reasoning effort; not benchmarked\) | Editable prop candidates for articulated animations\. | [Source 1](<https://github.com/wgsxm/PartCrafter>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [PartPacker](<https://github.com/nvlabs/partpacker>) | Explore image\-based 3D reconstruction with separate components\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · Not established from repository metadata; inspect terms | Extra High \(suggested reasoning effort; not benchmarked\) | Editable toy and prop candidates; check model and dependency licenses\. | [Source 1](<https://github.com/NVlabs/PartPacker>) |
| [Penpot AI Kit](<https://github.com/penpot/penpot-ai-kit>) | Connect agent workflows to Penpot design resources\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · CC\-BY\-4\.0 | Medium \(suggested reasoning effort; not benchmarked\) | Reusable design\-context handoffs and interface work\. | [Source 1](<https://github.com/penpot/penpot-ai-kit>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Phosphor Icons](<https://github.com/phosphor-icons/core>) | Access a consistent vector icon family\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | Medium \(suggested reasoning effort; not benchmarked\) | Game menus and app interfaces; use compatible license and attribution\. | [Source 1](<https://github.com/phosphor-icons/core>) |
| [Pixal3D](<https://github.com/tencentarc/pixal3d>) | Explore image\-guided detailed 3D generation research\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · MIT | Extra High \(suggested reasoning effort; not benchmarked\) | Compare original prop candidates at equivalent camera and scale\. | [Source 1](<https://github.com/TencentARC/Pixal3D>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [PixelCore](<https://github.com/xikhar/pixelcore>) | Explore code\-based pixel\-art generation or editing tools\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Original game sprite exploration and consistency review\. | [Source 1](<https://github.com/xikhar/pixelcore>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [primitives](<https://github.com/radix-ui/primitives>) | Build accessible interface components with composable low\-level primitives\. | Public code/link; setup, weights, third\-party accounts, and runtime costs not independently verified\. · MIT | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. | [Source 1](<https://github.com/radix-ui/primitives>) · [Source 2](<https://github.com/radix-ui/primitives/blob/main/README.md>) · [Source 3](<https://github.com/radix-ui/primitives/blob/main/LICENSE>) |
| [react\-spectrum](<https://github.com/adobe/react-spectrum>) | Use or study accessibility\-oriented UI components and interactions\. | Public code/link; setup, weights, third\-party accounts, and runtime costs not independently verified\. · Apache\-2\.0 | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. | [Source 1](<https://github.com/adobe/react-spectrum>) · [Source 2](<https://github.com/adobe/react-spectrum/blob/main/README.md>) · [Source 3](<https://github.com/adobe/react-spectrum/blob/main/LICENSE>) |
| [RPUI](<https://github.com/avias8/rpui>) | Explore game\-interface components for a Rattle stack\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Apache\-2\.0 | Medium \(suggested reasoning effort; not benchmarked\) | Reference only unless the existing project uses its runtime\. | [Source 1](<https://github.com/avias8/rpui>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [SAM 3D Objects](<https://github.com/facebookresearch/sam-3d-objects>) | Research reconstruction of a 3D asset from an image\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · Not established from repository metadata; inspect terms | Extra High \(suggested reasoning effort; not benchmarked\) | Prop prototype with rights\-cleared inputs; inspect scale and hidden surfaces\. | [Source 1](<https://github.com/facebookresearch/sam-3d-objects>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Simple Icons](<https://github.com/simple-icons/simple-icons>) | Access brand\-logo vectors for appropriate technology labels\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · CC0\-1\.0 | Medium \(suggested reasoning effort; not benchmarked\) | Use carefully under applicable trademark rules, not as original game artwork\. | [Source 1](<https://github.com/simple-icons/simple-icons>) |
| [Stable Fast 3D](<https://github.com/stability-ai/stable-fast-3d>) | Generate lightweight textured 3D candidates from a source image\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · Not established from repository metadata; inspect terms | Extra High \(suggested reasoning effort; not benchmarked\) | Original prop drafts; inspect model license and hardware compatibility\. | [Source 1](<https://github.com/Stability-AI/stable-fast-3d>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Step1X 3D](<https://github.com/stepfun-ai/step1x-3d>) | Research 3D generation workflows with image\-led assets\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · Apache\-2\.0 | Extra High \(suggested reasoning effort; not benchmarked\) | Test one controlled prop candidate before heavy model use\. | [Source 1](<https://github.com/stepfun-ai/Step1X-3D>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Storyboarder](<https://github.com/wonderunit/storyboarder>) | Plan film shots and storyboard timing visually\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Not established from repository metadata; inspect terms | Medium \(suggested reasoning effort; not benchmarked\) | Shot planning before rendering or recording footage\. | [Source 1](<https://github.com/wonderunit/storyboarder>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [SVGO](<https://github.com/svg/svgo>) | Optimize SVG source for delivery without unnecessary data\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | Medium \(suggested reasoning effort; not benchmarked\) | Reduce original vector asset size while preserving rendering\. | [Source 1](<https://github.com/svg/svgo>) |
| [Tabler Icons](<https://github.com/tabler/tabler-icons>) | Choose consistent line icons for common interface actions\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | Medium \(suggested reasoning effort; not benchmarked\) | Accessible controls, dashboards and launcher UI\. | [Source 1](<https://github.com/tabler/tabler-icons>) |
| [textual](<https://github.com/textualize/textual>) | Build terminal user interfaces with Python\. | Public code/link; setup, weights, third\-party accounts, and runtime costs not independently verified\. · MIT | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. | [Source 1](<https://github.com/Textualize/textual>) · [Source 2](<https://github.com/Textualize/textual/blob/main/README.md>) · [Source 3](<https://github.com/Textualize/textual/blob/main/LICENSE>) |
| [Theatre\.js](<https://github.com/theatre-js/theatre>) | Author editable animation curves and timed scene properties\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Apache\-2\.0 | High \(suggested reasoning effort; not benchmarked\) | Cinematic browser cameras and object choreography\. | [Source 1](<https://github.com/theatre-js/theatre>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [ToonCrafter](<https://github.com/doubiiu/tooncrafter>) | Experiment with generated interpolation between animation drawings\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · Apache\-2\.0 | High \(suggested reasoning effort; not benchmarked\) | Original 2D keyframe experiments; compare consistency and rights before use\. | [Source 1](<https://github.com/Doubiiu/ToonCrafter>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [TripoSG](<https://github.com/vast-ai-research/triposg>) | Research single\-image 3D shape generation\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. Model weights, datasets and assets may have separate access and license terms\. · MIT | Extra High \(suggested reasoning effort; not benchmarked\) | Original prop shape experiments; inspect silhouette and mesh quality\. | [Source 1](<https://github.com/VAST-AI-Research/TripoSG>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [UI UX Pro Max Skill](<https://github.com/nextlevelbuilder/ui-ux-pro-max-skill>) | Consult structured UX and visual design instructions\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | Medium \(suggested reasoning effort; not benchmarked\) | Review a specific landing page or HUD, not every feature at once\. | [Source 1](<https://github.com/nextlevelbuilder/ui-ux-pro-max-skill>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |

## Mapping &amp; spatial

| Resource | Use case | Access / license | Suggested effort | Notes | Source |
| --- | --- | --- | --- | --- | --- |
| [BlenderGIS](<https://github.com/domlysz/blendergis>) | Work with geographic data inside Blender\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · GPL\-3\.0 | High \(suggested reasoning effort; not benchmarked\) | Map\-scale environment blockout; check dataset rights and coordinate accuracy\. | [Source 1](<https://github.com/domlysz/BlenderGIS>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Infinigen](<https://github.com/princeton-vl/infinigen>) | Study procedural generation of varied natural and synthetic scenes\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · BSD\-3\-Clause | Extra High \(suggested reasoning effort; not benchmarked\) | Offline environment variation; check hardware and Blender requirements\. | [Source 1](<https://github.com/princeton-vl/infinigen>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |

## Testing &amp; performance

| Resource | Use case | Access / license | Suggested effort | Notes | Source |
| --- | --- | --- | --- | --- | --- |
| [claude\-code\-monitoring\-guide](<https://github.com/anthropics/claude-code-monitoring-guide>) | Reference material for observing and monitoring Claude Code activity\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested Medium for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/anthropics/claude-code-monitoring-guide>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [claude\-code\-security\-review](<https://github.com/anthropics/claude-code-security-review>) | Review code changes for potential security problems through a GitHub Action\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/anthropics/claude-code-security-review>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [defending\-code\-reference\-harness](<https://github.com/anthropics/defending-code-reference-harness>) | Explore defensive code review, threat modeling and remediation workflows\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/anthropics/defending-code-reference-harness>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [glTF Validator](<https://github.com/khronosgroup/gltf-validator>) | Check 3D model interchange files against glTF specification constraints\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Apache\-2\.0 | Medium \(suggested reasoning effort; not benchmarked\) | Catch invalid or unsupported exported files before release\. | [Source 1](<https://github.com/KhronosGroup/glTF-Validator>) |
| [oncall\-kit](<https://github.com/anthropics/oncall-kit>) | Review a human\-gated incident\-triage and on\-call support workflow\. | Public source page; hosted service, model, hardware and usage costs not audited\. · Unknown — check current repository license and any separate model or asset terms\. | Suggested High for integration; not a benchmark or model requirement\. | Public identity and stated purpose reviewed only\. Maintenance, installation, and full licensing terms not checked; verify before use\. | [Source 1](<https://github.com/anthropics/oncall-kit>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [OpenCV](<https://github.com/opencv/opencv>) | Process and measure images or videos using computer vision\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Apache\-2\.0 | High \(suggested reasoning effort; not benchmarked\) | Visual QA, motion tracking and frame analysis of owned media\. | [Source 1](<https://github.com/opencv/opencv>) |

## Video &amp; motion graphics

| Resource | Use case | Access / license | Suggested effort | Notes | Source |
| --- | --- | --- | --- | --- | --- |
| [Aegisub](<https://github.com/aegisub/aegisub>) | Edit subtitle timing and typesetting in a desktop environment\. | Public code/link; setup, weights, third\-party accounts, and runtime costs not independently verified\. · Unknown; not independently verified | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. | [Source 1](<https://github.com/Aegisub/Aegisub>) · [Source 2](<https://github.com/Aegisub/Aegisub/blob/master/README.md>) |
| [AndrewFrames](<https://github.com/bndrwe/andrewframes>) | Study code\-driven motion graphics in a Rattle workflow\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Apache\-2\.0 | High \(suggested reasoning effort; not benchmarked\) | Evaluate a toy title sequence before adopting the runtime\. | [Source 1](<https://github.com/Bndrwe/andrewframes>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [auto\-editor](<https://github.com/wyattblue/auto-editor>) | Automate media cuts using documented analysis rules, while retaining editorial review\. | Public code/link; setup, weights, third\-party accounts, and runtime costs not independently verified\. · Unlicense/public\-domain dedication \(review local terms\) | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. | [Source 1](<https://github.com/WyattBlue/auto-editor>) · [Source 2](<https://github.com/WyattBlue/auto-editor/blob/master/README.md>) · [Source 3](<https://github.com/WyattBlue/auto-editor/blob/master/LICENSE>) |
| [FableCut](<https://github.com/jcpsimmons/fablecut>) | Use an agent\-addressable browser timeline and edit data model\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Evaluate repeatable original\-video assembly and local review workflow\. | [Source 1](<https://github.com/jcpsimmons/fablecut>) |
| [Hyperframes](<https://github.com/heygen-com/hyperframes>) | Build programmatic videos from web\-based scenes and timelines\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Apache\-2\.0 | High \(suggested reasoning effort; not benchmarked\) | Reusable text/visual motion compositions\. | [Source 1](<https://github.com/heygen-com/hyperframes>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [LosslessCut](<https://github.com/mifi/lossless-cut>) | Make quick video trims where compatible streams can be copied\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · GPL\-2\.0 | Medium \(suggested reasoning effort; not benchmarked\) | Review clips and lightweight edit extraction; check keyframe boundaries\. | [Source 1](<https://github.com/mifi/lossless-cut>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Manim \(3Blue1Brown edition\)](<https://github.com/3b1b/manim>) | Animate mathematical objects and diagrams with code\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | Medium \(suggested reasoning effort; not benchmarked\) | Educational visualizations; use Community edition for general production\. | [Source 1](<https://github.com/3b1b/manim>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Motion Canvas](<https://github.com/motion-canvas/motion-canvas>) | Render precise code\-authored animated diagrams and scenes\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Educational animation and reusable science\-visualization timelines\. | [Source 1](<https://github.com/motion-canvas/motion-canvas>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [MoviePy](<https://github.com/zulko/moviepy>) | Edit and compose video programmatically from Python\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | Medium \(suggested reasoning effort; not benchmarked\) | Short automation edits and comparison reels; use FFmpeg for large pipelines\. | [Source 1](<https://github.com/Zulko/moviepy>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [mpv](<https://github.com/mpv-player/mpv>) | Play media for visual and audio inspection with scriptable controls\. | Public code/link; setup, weights, third\-party accounts, and runtime costs not independently verified\. · Unknown; not independently verified | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. | [Source 1](<https://github.com/mpv-player/mpv>) · [Source 2](<https://github.com/mpv-player/mpv/blob/master/README.md>) |
| [OpenCut](<https://github.com/opencut-app/editor>) | Explore an interactive video editor for multiple platforms\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | Medium \(suggested reasoning effort; not benchmarked\) | Assemble review footage and title cards\. | [Source 1](<https://github.com/OpenCut-app/editor>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [p5\.js](<https://github.com/processing/p5.js>) | Sketch code\-driven visual and interaction experiments in a browser\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · LGPL\-2\.1 | Medium \(suggested reasoning effort; not benchmarked\) | Quick diagrams, procedural patterns and exploratory prototypes\. | [Source 1](<https://github.com/processing/p5.js>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [Practical RIFE](<https://github.com/hzwer/practical-rife>) | Interpolate video frames for motion continuity tests\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | High \(suggested reasoning effort; not benchmarked\) | Use on owned media; do not represent added frames as original capture\. | [Source 1](<https://github.com/hzwer/Practical-RIFE>) · [Source 2](<https://x.com/everyonebpup/status/2137120456121409974>) |
| [srt](<https://github.com/cdown/srt>) | Process SubRip subtitle text with Python\. | Public code/link; setup, weights, third\-party accounts, and runtime costs not independently verified\. · MIT | Medium for straightforward setup; High for nontrivial integration and review \(editorial recommendation, not benchmark\)\. | README and repository identity checked; no installation, technical benchmark, or pricing verification performed\. | [Source 1](<https://github.com/cdown/srt>) · [Source 2](<https://github.com/cdown/srt/blob/develop/README.rst>) · [Source 3](<https://github.com/cdown/srt/blob/develop/LICENSE>) |
| [VidAI](<https://github.com/sageships/vidai>) | Explore JSON\-driven terminal video editing\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · Not established from repository metadata; inspect terms | Medium \(suggested reasoning effort; not benchmarked\) | Assemble shots from owned footage reproducibly; inspect exact output\. | [Source 1](<https://github.com/sageships/vidai>) |
| [Video Assembly Kit](<https://github.com/edusouzamarques/video-assembly-kit>) | Plan and assemble videos through a structured edit manifest\. | Public source page; no fee to browse\. Dependencies, services and hardware may incur costs\. · MIT | Medium \(suggested reasoning effort; not benchmarked\) | Reproducible video delivery with source\-aware workflow\. | [Source 1](<https://github.com/edusouzamarques/video-assembly-kit>) |
