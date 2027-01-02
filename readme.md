# Awesome AECO [![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![MCP Calls](https://mcp.awesome-aeco.org/badge/calls.svg)](https://mcp.awesome-aeco.org/stats) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25464266.svg)](https://doi.org/10.5281/zenodo.25464266)

AECO stands for Architecture, Engineering, Construction, and Operations. It refers to the integrated process of designing, building, and managing a building or infrastructure project throughout its lifecycle, from the initial design to ongoing maintenance and operations. This process involves various disciplines working together to create and manage a built environment.

> A curated list of awesome AECO resources, tools, and technologies.
> Inspired by [Awesome](https://github.com/sindresorhus/awesome).

> **Don't reinvent the wheel:** Search the [web directory](https://awesome-aeco.org/awesome/), connect your AI coding agent via MCP (`https://mcp.awesome-aeco.org/mcp` or `npx -y awesome-aeco-mcp`), or install the agent skill (`npx skills add awesome-aeco/Awesome-AECO`) so your agent checks existing AECO libraries before building from scratch.

>
> **Built an AECO tool?** [Submit it via the 1-minute form](https://github.com/awesome-aeco/Awesome-AECO/issues/new?template=suggest-resource.yml) (no Git required) or open a PR. Listed tools are automatically indexed in [awesome-aeco.org](https://awesome-aeco.org/awesome/), `catalog.json`, `llms.txt`, and `awesome-aeco-mcp`.
>
> **Find this useful?** [Star `awesome-aeco/Awesome-AECO` on GitHub](https://github.com/awesome-aeco/Awesome-AECO) so more AECO developers and coding agents discover it.
>
> **Stay updated:** Subscribe to the [Open AECO Digest newsletter](https://awesomeaeco.substack.com) or [RSS feed](https://awesome-aeco.org/feed.xml), and follow on [LinkedIn](https://www.linkedin.com/company/awesome-aeco), [X](https://x.com/Awesome_AECO), [Bluesky](https://bsky.app/profile/awesome-aeco.org), and [YouTube](https://www.youtube.com/@Awesome-AECO).

## Contents

- [Awesome AECO](#awesome-aeco-)
  - [Contents](#contents)
  - [BIM (Building Information Modeling)](#bim-building-information-modeling)
  - [CAD (Computer-Aided Design)](#cad-computer-aided-design)
  - [Revit Plugins \& Extensions](#revit-plugins--extensions)
  - [Simulation \& Analysis](#simulation--analysis)
  - [Energy \& Sustainability](#energy--sustainability)
  - [Parametric \& Computational Design](#parametric--computational-design)
  - [IoT \& Smart Buildings](#iot--smart-buildings)
  - [Facility \& Asset Management](#facility--asset-management)
  - [Generative Design](#generative-design)
  - [ArchViz \& Rendering](#archviz--rendering)
  - [Construction Automation \& Robotics](#construction-automation--robotics)
  - [AI \& Automation for AECO](#ai--automation-for-aeco)
  - [Digital Twins](#digital-twins)
  - [GIS \& Mapping](#gis--mapping)
  - [Project Management \& Scheduling](#project-management--scheduling)
  - [Cost Estimation \& Quantity Takeoff](#cost-estimation--quantity-takeoff)
  - [Open-Source ERP \& Business Operations](#open-source-erp--business-operations)
  - [Sample Models \& Datasets](#sample-models--datasets)
  - [FAQ](#faq)
  - [Related Lists](#related-lists)
  - [Contribute](#contribute)
  - [License](#license)

---

## BIM (Building Information Modeling)

- **IfcOpenShell**
  Open-source toolkit and geometry engine for BuildingSMART IFC files. Enables reading, writing, and modifying BIM models via a C++ library and Python API.
  *GitHub: [IfcOpenShell/IfcOpenShell](https://github.com/IfcOpenShell/IfcOpenShell)*

- **xBIM Toolkit**
  The eXtensible BIM Toolkit for .NET, providing libraries to work with IFC data (read, create, validate). Allows developers on the Microsoft stack to build BIM applications.
  *GitHub: [xBimTeam/XbimEssentials](https://github.com/xBimTeam/XbimEssentials)*

- **BIMserver**
  Open-source BIM server platform (Java) that stores and manages building models using IFC. Acts as a model database with versioning and multi-user collaboration.
  *GitHub: [opensourceBIM/BIMserver](https://github.com/opensourceBIM/BIMserver)*

- **IFC.js**
  JavaScript toolkit (WASM-powered) for bringing IFC BIM data into web applications. Includes `web-ifc` for fast parsing and `web-ifc-three` for viewing in Three.js.
  *GitHub: [ThatOpen/engine_web-ifc](https://github.com/ThatOpen/engine_web-ifc)*

- **That Open Engine Fragments**
  High-performance 3D engine for efficiently handling massive amounts of BIM data using the Fragments format.
  *GitHub: [ThatOpen/engine_fragment](https://github.com/ThatOpen/engine_fragment)*

- **That Open UI Components**
  Collection of web components designed for Building Information Modeling (BIM) applications.
  *GitHub: [ThatOpen/engine_ui-components](https://github.com/ThatOpen/engine_ui-components)*

- **Speckle**
  Open-source AEC data platform ("Git for BIM") that enables real-time collaboration and interoperability by streaming geometry and data between design tools.
  *GitHub: [specklesystems/speckle-server](https://github.com/specklesystems/speckle-server)*

- **BHoM (Buildings and Habitats object Model)**
  A collaborative computational framework and data schema for the built environment. Defines a core object model for AEC domains (structure, environment, MEP, etc.).
  *GitHub: [BHoM/BHoM](https://github.com/BHoM/BHoM)*

- **Revit SDK Samples**
  Revit SDK documentation and samples demonstrating Revit API usage for automation and plugin development, maintained by Autodesk's Jeremy Tammik.
  *GitHub: [jeremytammik/RevitSdkSamples](https://github.com/jeremytammik/RevitSdkSamples)*

- **BIMsurfer**
  Web-based BIM viewer for IFC models with clash detection and collaboration features.
  *GitHub: [opensourceBIM/BIMsurfer](https://github.com/opensourceBIM/BIMsurfer)*

- **GomeraX**
  Experimental IFC viewer with AI-powered BIM assistant. Features WebGL and WebGPU rendering, advanced sectioning, first-person navigation, element clustering, and natural language commands for model interaction via local LLM.
  *GitHub: [salpbes/GomeraX](https://github.com/salpbes/GomeraX)*

- **dotBIM (.bim)**
  Minimalist file format for BIM.
  *GitHub: [paireks/dotbim](https://github.com/paireks/dotbim)*

- **xeokit convert**
  Convert BIM and AEC models directly into XKT files with JavaScript for super fast loading into xeokit.
  *GitHub: [xeokit/xeokit-convert](https://github.com/xeokit/xeokit-convert)*

- **xeokit BIM Viewer**
  Bundled BIM Viewer built on top of xeokit SDK with features like measurements, tree view explorer, annotations, slicing, first-person navigation.
  *GitHub: [xeokit/xeokit-bim-viewer](https://github.com/xeokit/xeokit-bim-viewer)*

- **xeokit SDK**
  Productive open-source JavaScript SDK and 3D engine with its own WebGL renderer and extensive library of feature examples for viewing BIM, IFC, BCF, Revit, Point Clouds and other with real-world coordinates and double precision with XKT format.
  *GitHub: [xeokit/xeokit-sdk](https://github.com/xeokit/xeokit-sdk)*

- **IFClite**
  Open-source toolkit for working with IFC files in the browser, on a server, or in a desktop app. Features a WebGPU 3D viewer, IFC4/IFC4X3 support, BCF collaboration, IDS compliance checking, bSDD lookup, 2D drawing generation, and export to IFC, glTF, CSV, JSON, and Parquet.
  *GitHub: [LTplus-AG/ifc-lite](https://github.com/LTplus-AG/ifc-lite)*

- **goifc**
  Pure-Go, cgo-free IFC reader: parses STEP, walks the spatial and semantic model, tessellates geometry, and labels every quantity with where it came from (authored Qto or derived from geometry). Geometry bounds are checked against IfcOpenShell on public sample models.
  *GitHub: [blox-eng/goifc](https://github.com/blox-eng/goifc)*

- **Massing**
  Open, self-hosted, IFC-native AEC platform spanning acquisition through turnover on a single model. Browser-based IFC authoring on That Open Fragments and IfcOpenShell, federated clash detection, IDS validation, BCF round-trip, generated 2D plans, sections and elevations, a ~100-module general contracting portal with RFIs, pay apps and CPM scheduling, and a development proforma with JV waterfall.
  *GitHub: [ibuilder/massing](https://github.com/ibuilder/massing)*

- **BIM Guard**
  Open-source BIM compliance application with a FastAPI backend and Svelte frontend. Upload IFC models, extract compliance rules from regulatory documents, validate against buildingSMART IDS and ISO 19650 naming, and generate reports with BCF issues.
  *Website: [bim-guard.xyz](https://bim-guard.xyz/) · GitHub: [maicen/bim-guard](https://github.com/maicen/bim-guard)*

- **OpenSKP**
  Open-source toolkit for reading, writing, and converting SketchUp (`.skp`) files in five languages, with exports including GLB, OBJ, STL, PLY, DXF, IFC4, and Fragments.
  *GitHub: [iamahsanmehmood/openskp](https://github.com/iamahsanmehmood/openskp)*

- **AEC Open Source Directory**
  Curated directory of open-source projects for architecture, engineering, and construction, with a browsable live frontend.
  *Website: [directory.opensource.construction](https://directory.opensource.construction/) · GitHub: [opensource-construction/osc-directory](https://github.com/opensource-construction/osc-directory)*

- **Voxelization Toolkit**
  Toolkit for analyzing IFC building models with voxel-based geometry, including volume calculations, evacuation-distance analysis, and building-code checks.
  *GitHub: [IfcOpenShell/voxelization_toolkit](https://github.com/IfcOpenShell/voxelization_toolkit)*

- **IFC Flow Map**
  Visual, node-based tool for viewing, filtering, transforming, analyzing, and exporting IFC building data.
  *GitHub: [louistrue/ifc-flow](https://github.com/louistrue/ifc-flow)*

- **IFC Classifier**
  Browser-based tool for viewing IFC models and assigning, managing, and exporting element classifications.
  *GitHub: [louistrue/ifc-classifier](https://github.com/louistrue/ifc-classifier)*

- **HoneyIFC**
  Desktop application for browsing IFC 2x3 and IFC4 model data and exporting structured data to spreadsheets.
  *GitHub: [IliaShkola/honey-ifc](https://github.com/IliaShkola/honey-ifc)*

- **BIM Open Schema**
  Open specification for BIM data, including geometry, stored in compact Parquet-based files for data exchange and analysis.
  *GitHub: [ara3d/bim-open-schema](https://github.com/ara3d/bim-open-schema)*

- **Ara 3D WebGL**
  WebGL viewer for large building and infrastructure models represented as BIM Open Schema files.
  *GitHub: [ara3d/ara3d-webgl](https://github.com/ara3d/ara3d-webgl)*

- **Open BIM Components**
  Collection of Three.js-based tools for building browser-based BIM applications, including model processing, floor-plan navigation, and DXF export.
  *GitHub: [ThatOpen/engine_components](https://github.com/ThatOpen/engine_components)*

- **Speckle2Graph**
  Python library that converts Revit and IFC models from Speckle into Neo4j graphs while preserving model relationships and hierarchies.
  *GitHub: [regenbuild/Speckle2Graph](https://github.com/regenbuild/Speckle2Graph)*

- **GeometryGymIFC**
  C# classes for generating and parsing IFC files, supporting IFC2x3, IFC4 and infrastructure extensions such as IFC4.3.
  *GitHub: [GeometryGym/GeometryGymIFC](https://github.com/GeometryGym/GeometryGymIFC)*

- **Information Delivery Specification (IDS)**
  buildingSMART XML-based standard for defining IFC information delivery requirements, with the schema, examples and documentation.
  *GitHub: [buildingSMART/IDS](https://github.com/buildingSMART/IDS)*

- **buildingSMART Data Dictionary**
  Repository and documentation for the bSDD, an online service hosting classifications, properties, allowed values and units for the built environment.
  *GitHub: [buildingSMART/bSDD](https://github.com/buildingSMART/bSDD)*

- **Elements**
  Open-source C# library for building BIM applications, with a geometry kernel and core building element types.
  *GitHub: [hypar-io/Elements](https://github.com/hypar-io/Elements)*

- **3D House Planner**
  Free browser-based 2D/3D floor planner for houses and apartments with a furniture catalog, IFC import and export to IFC, GLB, OBJ, STL, DXF, SVG and PNG.
  *Website: [3dhouseplanner.com](https://www.3dhouseplanner.com/)*

- **IFC Checker**
  Browser-based checker that tests IFC models against buildingSMART IDS requirements, shows the results in tables with only the failing values marked, and turns selected results into BCF issues. Includes an IDS editor.
  *Website: [ifcchecker.com](https://ifcchecker.com/)*

- **BIMpedia**
  Free browser tools for BIM coordination and information management (BEP, MIDP, LOD/LOIN, IDS, clash matrices, BCF, COBie checks), with plain-language lessons and an ISO 19650 reference. Exports to Excel, PDF and Word; no sign-up.
  *Website: [bimpedia.org](https://bimpedia.org/)*

- **rvt**
  Open-source library for parsing the native Autodesk Revit (`.rvt`) file format directly without requiring Revit.
  *GitHub: [phi-ag/rvt](https://github.com/phi-ag/rvt)*

- **BimDown**
  Open, plain-text BIM format representing a building as a folder of CSV tables and GeoJSON geometry per level.
  *Website: [bim.jouledown.com](https://bim.jouledown.com/) · GitHub: [NovaShang/BimDown](https://github.com/NovaShang/BimDown)*

- **BCF-XML**
  buildingSMART file-based XML specification for the BIM Collaboration Format, used to exchange model issues, viewpoints, and comments across BIM tools.
  *GitHub: [buildingSMART/BCF-XML](https://github.com/buildingSMART/BCF-XML)*

- **BCF-API**
  buildingSMART REST API specification for server-based BIM Collaboration Format issue management and OpenCDE workflows.
  *GitHub: [buildingSMART/BCF-API](https://github.com/buildingSMART/BCF-API)*

- **ifc-neo4j-quality-checks**
  Imports an IFC model into Neo4j, runs eight Cypher data-quality checks, exports CSV evidence and presents the results in a Streamlit app.
  *GitHub: [awesome-aeco/ifc-neo4j-quality-checks](https://github.com/awesome-aeco/ifc-neo4j-quality-checks)*

- **aeco-3d-viewer**
  Browser viewer for GLB meshes and Gaussian splats (PLY, SPZ) that opens local files or models passed in the URL, with no build step.
  *GitHub: [awesome-aeco/aeco-3d-viewer](https://github.com/awesome-aeco/aeco-3d-viewer)*

- **Plumbset**
  Browser (WebAssembly) and CLI openBIM model-checking platform for IFC2x3, IFC4, and IFC4.3 covering schema validation, buildingSMART IDS checks, clash detection, model diffing, and BCF export, backed by an MIT-licensed Rust IFC parser (`plumbset-ifc`). The platform has a free tier and a paid Pro plan.
  *Website: [plumbset.app](https://plumbset.app/) · GitHub: [Huckcity/plumbset-ifc](https://github.com/Huckcity/plumbset-ifc)*

- **Bldrs Share**
  Browser-based viewer and collaboration platform for IFC 2x3 and IFC4 models, with STL and OBJ support, element search, section planes, shareable links and model versioning in Git.
  *GitHub: [bldrs-ai/Share](https://github.com/bldrs-ai/Share)*

- **IFC4.x-development**
  buildingSMART International's development repository for IFC 4.3 and later, holding the specification source and post-release corrections to the ISO-published IFC4.3.2.0 text.
  *GitHub: [buildingSMART/IFC4.x-development](https://github.com/buildingSMART/IFC4.x-development)*

- **Cloud2BIM**
  Python research code that converts point clouds into parametric BIM entities, using point density analysis and morphological image operations to segment walls, slabs and openings.
  *GitHub: [VaclavNezerka/Cloud2BIM](https://github.com/VaclavNezerka/Cloud2BIM)*

- **Bimlyte**
  Free browser-based IFC viewer, BCF 2.1/3.0 issue manager and IDS 1.0 validator for IFC2x3, IFC4 and IFC4.3 models. All three work together in one project, with a project dashboard, configurable PDF reports, and Excel export.
  *Website: [bimlyte.com](https://www.bimlyte.com/)*

- **IFC revision GlobalId inventory check**
  Compares two CSV inventories by independent authoring keys to flag changed or duplicate IFC GlobalIds and elements listed in only one revision. It runs locally in a browser and reports row positions for review, without reading IFC geometry.
  *Website: [kit.chcbz.net](https://kit.chcbz.net/tools/ifc-revision-globalid-inventory-review/) · GitHub: [chcbz/kit](https://github.com/chcbz/kit)*

- **Project Viewer & Organizer**
  Read-only, offline viewer for whole project folders that shows IFC models (federation, storeys, sections, walk and fly navigation, clash detection with BCF 2.1 export, quantities), DWG/DXF drawings, PDF, Word and Excel files in one window, as a desktop app for Windows, macOS and Linux and as an offline web app for tablets. Licensed GPL-3.0.
  *Website: [project-viewer-organizer.github.io](https://project-viewer-organizer.github.io/project-viewer/) · GitHub: [project-viewer-organizer/project-viewer](https://github.com/project-viewer-organizer/project-viewer)*

- **aecxonomy**
  Open SKOS taxonomy for architecture, engineering, construction and operations (AECO) with 1,118 concepts in 16 branches, US/UK labels, 5W1H routing tags for AI agents, SHACL checks, and opt-in links to IFC 4.3, BOT, Brick, RealEstateCore, Uniclass and Wikidata.
  *Website: [aecoware.github.io](https://aecoware.github.io/aecxonomy/) · GitHub: [Aecoware/aecxonomy](https://github.com/Aecoware/aecxonomy)*

- **mutinybim**
  Open-source building model engine with a shared kernel, trade add-ons, and a script-first tool server so people and AI agents can edit the same model together.
  *Website: [mutinybim.com](https://mutinybim.com/) · GitHub: [permitzip/mutinybim](https://github.com/permitzip/mutinybim)*

- **RCC4All**
  Open-source platform from TU Wien for checking IFC-based BIM models against regulatory and technical requirements.
  *GitHub: [Digital-Building-Process-TU-Wien/rcc4all](https://github.com/Digital-Building-Process-TU-Wien/rcc4all)*

- **openBIMstudio**
  Open, local-first BIM workspace that runs in a browser or desktop app for IFC and DWG/DXF modeling, clash detection, sheets, and PDF issue without uploading files.
  *Website: [openbimstudio.amdghedy.workers.dev](https://openbimstudio.amdghedy.workers.dev/) · GitHub: [amdghedy/openBIMstudio](https://github.com/amdghedy/openBIMstudio)*

- **OpenBuild Stack**
  Independent directory of 40 verified free, open-source, and lightweight AEC tools across point clouds and LiDAR, open BIM and CAD, Revit automation, rendering, and PDF markup, with license, release, and platform details and notes on the paid products each tool can replace. It also offers guides and comparisons such as CloudCompare vs. Autodesk ReCap Pro.
  *Website: [openbuildstack.com](https://openbuildstack.com)*

- **Vynoriq NameGuard**
  Free, open-source checker for drawing and document file names against ISO 19650 naming rules, with editable codes, duplicate detection and CSV export. Runs in the browser and files are not uploaded.
  *Website: [vynoriq.com](https://vynoriq.com/tools/nameguard/) · GitHub: [vynoriq/free-tools](https://github.com/vynoriq/free-tools/tree/HEAD/naming-checker)*

- **HyperSeven CAD**
  Free (closed-source) architecture CAD and BIM app for macOS and Windows with a built-in command line and MCP server, so AI agents can model buildings and save IFC, DWG and PDF drawing sets. The agent guide, plugin and example files are MIT-licensed.
  *Website: [hypersevenlabs.com](https://hypersevenlabs.com/en/cad) · GitHub: [dongyoun/hyperseven-cad-mcp](https://github.com/dongyoun/hyperseven-cad-mcp)*

- **Floorprint**
  iPhone app that scans rooms with the LiDAR sensor and turns them into floor plans with approximate dimensions, without an account. Scanning and single-room PDFs are free, while DXF and IFC4 export are one-time purchases.
  *Website: [floorprint.pages.dev](https://floorprint.pages.dev/floorprint/en/)*

- **OpenConstructionDesign**
  Open-source CAD-BIM editor for Windows, macOS and Linux that reads and writes IFC. AI agents can connect to it over MCP.
  *Website: [openconstructiondesign.com](https://openconstructiondesign.com/) · GitHub: [datadrivenconstruction/OpenConstructionDesign](https://github.com/datadrivenconstruction/OpenConstructionDesign)*

- **Muestro**
  Open-source viewer for IFC, gbXML, CityGML, DWG, DXF and many other files, in the browser or as an app for macOS, Windows and Linux. Files are read on the device and not uploaded.
  *Website: [nuance-dev.github.io](https://nuance-dev.github.io/muestro/) · GitHub: [nuance-dev/muestro](https://github.com/nuance-dev/muestro)*

- **TUM Open Infra Platform**
  Open-source C++ package for viewing and checking IFC data in civil engineering and infrastructure, complete with its own EXPRESS parser and C++ class generator.
  *GitHub: [tumcms/Open-Infra-Platform](https://github.com/tumcms/Open-Infra-Platform)*

- **BIM Examiner**
  Web application for importing, viewing and evaluating IFC models in teaching and research workflows, built with FastAPI, React/Vite and PostgreSQL.
  *GitHub: [tumcms/BIM-Examiner](https://github.com/tumcms/BIM-Examiner)*

- **OpenBIM.rs IFC**
  Rust library and command-line tool for reading, validating, editing and writing IFC data in STEP and ifcXML, keeping entities it does not recognize intact on round trip. Dual-licensed under AGPL-3.0-or-later or a commercial licence.
  *Website: [openbimrs.github.io](https://openbimrs.github.io/ifc/) · GitHub: [openbimrs/ifc](https://github.com/openbimrs/ifc)*

- **Open BIM Suite**
  Desktop and browser viewer that opens IFC, Revit, SketchUp, Tekla, DWG/DXF, STEP and point cloud files, with measuring, sectioning, IFC export and export of plans and sections to DWG, DXF and PDF. Includes an MCP server that lets AI agents drive the desktop app; its own source is LGPL-3.0-or-later, while desktop builds include proprietary Revit and Inventor libraries and the browser version includes the proprietary Inventor library.
  *GitHub: [OpenAEC-Foundation/open-bim-suite](https://github.com/OpenAEC-Foundation/open-bim-suite)*

- **bimifc**
  Pure-Rust IFC4 (STEP) and IFC5 (IFCX) parser and geometry processor with lazy decoding, SIMD-accelerated scanning, a Leptos and Bevy web viewer (WebGPU/WebGL2), and a Ratatui terminal 3D viewer. Published on crates.io under MPL-2.0.
  *Website: [bimifc.de](https://bimifc.de/) · GitHub: [holg/bimifc](https://github.com/holg/bimifc)*

## CAD (Computer-Aided Design)

- **FreeCAD**
  Free, open-source parametric 3D CAD modeler with a modular architecture. Includes an Arch Workbench for BIM and supports exporting to IFC, DWG, and STEP.
  *GitHub: [FreeCAD/FreeCAD](https://github.com/FreeCAD/FreeCAD)*

- **LibreCAD**
  Open-source 2D CAD drawing tool based on QCAD's community edition. Provides a cross-platform GUI for drafting with DXF/DWG support.
  *GitHub: [LibreCAD/LibreCAD](https://github.com/LibreCAD/LibreCAD)*

- **BRL-CAD**
  Mature open-source solid modeling system featuring a powerful CSG geometry engine and high-performance ray tracing.
  *GitHub: [BRL-CAD/brlcad](https://github.com/BRL-CAD/brlcad)*

- **OpenSCAD**
  "The Programmer's Solid 3D CAD Modeller." Users create 3D models by writing scripts that define primitives and boolean operations.
  *GitHub: [openscad/openscad](https://github.com/openscad/openscad)*

- **SolveSpace**
  A lightweight, parametric 2D/3D CAD program supporting constraint-based sketching and exports to STEP/DXF/STL.
  *GitHub: [solvespace/solvespace](https://github.com/solvespace/solvespace)*

- **CadQuery**
  Python-based parametric CAD scripting framework for mechanical and architectural design.
  *GitHub: [CadQuery/cadquery](https://github.com/CadQuery/cadquery)*

- **ArchLang**
  Open-source (MIT) DSL for floor plans that compiles `.arch` source to SVG, DXF and PDF with linting and geometric validation, and reads a plan back as rooms, areas, adjacency and an access graph without rendering an image.
  *Website: [archlang.uk](https://archlang.uk/) · GitHub: [ChanMeng666/archlang](https://github.com/ChanMeng666/archlang)*

- **Prompt2CAD**
  Browser-based AI CAD workspace that turns natural-language requirements into dimensioned 3D models for physical objects. Useful for early AECO components, interior fixtures, furniture, and fabrication-ready concepts with STEP, DXF, STL, OBJ, and GLB export.
  *Website: [prompt2cad.com](https://prompt2cad.com)*

- **conversion-tables**
  Exact unit conversion factors, architectural and engineering drawing scale factors, and fractional inch tables as JSON and CSV. Values derive from the legal definitions (inch, pound, US and imperial gallon) rather than being transcribed, and exact definitions are kept separate from approximate conventions. No runtime or dependencies.
  *GitHub: [Fluxcotech/conversion-tables](https://github.com/Fluxcotech/conversion-tables)*

- **Open CASCADE Technology**
  C++ platform for developing 3D surface and solid modeling, CAD data exchange, visualization, manufacturing, and numerical simulation software.
  *GitHub: [Open-Cascade-SAS/OCCT](https://github.com/Open-Cascade-SAS/OCCT)*

- **rhino3dm**
  Libraries for creating, inspecting, and exchanging Rhino geometry in .NET, Python, and JavaScript applications without requiring Rhino.
  *GitHub: [mcneel/rhino3dm](https://github.com/mcneel/rhino3dm)*

- **Pascal Editor**
  Open-source, local-first 3D building editor built with React Three Fiber and WebGPU. Runs in the browser or from the CLI, and connects AI agents through MCP.
  *GitHub: [pascalorg/editor](https://github.com/pascalorg/editor)*

- **Open CAD Studio**
  Open-source 2D drafting and 3D modeling application for desktop and web, built with Rust, with DWG and DXF support.
  *GitHub: [HakanSeven12/OpenCADStudio](https://github.com/HakanSeven12/OpenCADStudio)*

- **LibreDWG**
  GNU C library for reading and writing the DWG file format used by AutoCAD.
  *GitHub: [LibreDWG/libredwg](https://github.com/LibreDWG/libredwg)*

- **ACadSharp**
  C# library for reading and writing DXF and DWG files in .NET applications.
  *GitHub: [DomCR/ACadSharp](https://github.com/DomCR/ACadSharp)*

- **QCAD**
  Open-source 2D CAD application for technical drawings and plans, with DXF support.
  *GitHub: [qcad/qcad](https://github.com/qcad/qcad)*

- **House Planner**
  Self-hosted web planner for a private house with a true-scale 2D plan, 3D view, site overlay, utility layouts, design checks and a bill of materials.
  *GitHub: [egmalt/house-planner](https://github.com/egmalt/house-planner)*

- **Room Meadow**
  Browser-based 2D floor plan editor for drawing measured rooms, placing doors and furniture, and checking clearances. Drawing and watermarked PNG export are free without an account, and print-to-scale PDF export uses credits.
  *Website: [roommeadow.com](https://roommeadow.com/floor-plan-maker)*

- **Online 3D Viewer**
  Browser-based 3D, CAD, and BIM model viewer and embeddable JavaScript library supporting IFC, STEP, IGES, BREP, Rhino 3DM, FreeCAD FCStd, glTF, OBJ, STL, and FBX.
  *Website: [3dviewer.net](https://3dviewer.net/) · GitHub: [kovacsv/Online3DViewer](https://github.com/kovacsv/Online3DViewer)*

- **Rodeo**
  Open-source browser-based 2D/3D CAD editor and CLI converter that opens and saves Vectorworks files and reads DWG, Revit, SketchUp, IFC, Rhino, and Archicad models.
  *Website: [rodeo.build](https://rodeo.build/) · GitHub: [rodeobuild/rodeo](https://github.com/rodeobuild/rodeo)*

- **dwg2dxf-converter**
  Standalone, zero-dependency DWG-to-DXF converter for JavaScript and Node.js powered by LibreDWG compiled to WebAssembly.
  *GitHub: [JosephESSEY/dwg2dxf-converter](https://github.com/JosephESSEY/dwg2dxf-converter)*

- **mlightcad CAD Viewer**
  Browser-based DXF and DWG viewer and editor that runs entirely client-side with no backend server required.
  *Website: [mlightcad.com](https://mlightcad.com/cad-viewer.html) · GitHub: [mlightcad/cad-viewer](https://github.com/mlightcad/cad-viewer)*

- **FluidCAD**
  Open-source parametric B-Rep CAD modeling application combining visual and code-driven workflows on OpenCascade.
  *Website: [fluidcad.io](https://fluidcad.io/) · GitHub: [Fluid-CAD/FluidCAD](https://github.com/Fluid-CAD/FluidCAD)*

- **OpenGeometry**
  Open-source B-Rep and AEC geometry CAD kernel built for both developers and AI agents.
  *Website: [opengeometry.io](https://opengeometry.io/) · GitHub: [OpenGeometry-io/OpenGeometry](https://github.com/OpenGeometry-io/OpenGeometry)*

- **dxf-viewer**
  WebGL-accelerated 2D DXF viewer written in JavaScript for rendering CAD drawings in the browser.
  *GitHub: [vagran/dxf-viewer](https://github.com/vagran/dxf-viewer)*

- **dxf-parser**
  JavaScript parser that converts DXF CAD drawings into structured JSON objects for analysis and browser rendering.
  *GitHub: [gdsestimating/dxf-parser](https://github.com/gdsestimating/dxf-parser)*

- **smlibpy**
  WebAssembly NURBS and B-Rep CAD kernel based on SMLib for JavaScript, Node.js, and Python applications.
  *Website: [smlibpy.classcad.ch](https://smlibpy.classcad.ch/) · GitHub: [awv-informatik/smlibpy](https://github.com/awv-informatik/smlibpy)*

- **TrueDraft CAD**
  Open-source 2D architectural floor plan editor that runs in the browser, with DXF import, automatic room detection and a live 3D cutaway view. Exports to-scale vector PDF drawings, layered DXF R12 files, OBJ meshes and material takeoff schedules.
  *Website: [truedraftcad.com](https://www.truedraftcad.com/) · GitHub: [truedraftcad/truedraft-cad](https://github.com/truedraftcad/truedraft-cad)*

- **DWG Plotter**
  Free, open-source in-browser DWG and DXF viewer that plots layouts to vector PDF at their real sheet size, using LibreDWG compiled to WebAssembly so drawings are never uploaded.
  *Website: [dwgplotter.com](https://dwgplotter.com/) · GitHub: [Anderton722/dwgplotter](https://github.com/Anderton722/dwgplotter)*

- **OpenCAD SketchUp Viewer**
  MIT-licensed browser viewer for SketchUp (.skp) files that supports switching saved scenes, section views and measurements, with files processed locally in the browser.
  *Website: [gyutae-kim.github.io](https://gyutae-kim.github.io/opencad-skp/en/) · GitHub: [GyuTae-Kim/opencad-skp](https://github.com/GyuTae-Kim/opencad-skp)*

- **PlanDL**
  Open-source (MIT) text language for grid-based floor plans, designed for AI agents. A CLI checks a plan for reachable rooms, door swings, windows, fixtures and furniture clearances, and renders SVG and PNG.
  *Website: [plandl.org](https://plandl.org/) · GitHub: [plandl/plandl](https://github.com/plandl/plandl)*

- **Structural CAD Analyzer**
  Open-source geometric analysis and quality control tool for reinforced concrete structural drawings in DWG and DXF formats. Identifies columns, shear wall candidates, beams and grid lines, with traceable results for engineering review.
  *GitHub: [serhanapak/pafta_araci](https://github.com/serhanapak/pafta_araci)*

- **LoopFlow**
  Helps Rhino users update 2D drawings and layout documentation as their 3D models change from schematic design through construction documentation.
  *Website: [chihyu-tsai.com](https://chihyu-tsai.com/loopflow/) · GitHub: [ChihyuTsai-Oli/LoopFlow](https://github.com/ChihyuTsai-Oli/LoopFlow)*

- **Pinup Preflight**
  Pinup Preflight checks architectural PDFs for incorrect sheet sizes, small labels, low-resolution images and fonts that aren’t embedded. It compares two exports in your browser so you can see which sheets still need review before printing.
  *Website: [skygao01.github.io](https://skygao01.github.io/pinup-preflight/Pinup-Preflight.html) · GitHub: [SkyGao01/pinup-preflight](https://github.com/SkyGao01/pinup-preflight)*

- **Struda**
  Free browser viewer and converter for SketchUp (.skp), IFC, DXF, STEP, Rhino 3DM and mesh files that opens them on the device without uploading, shows sizes, tags and materials, and measures with a tape tool, so models can be checked without installing CAD software. Models can be saved as SketchUp 2021+, STL, 3MF, OBJ, GLB, FBX or DAE; AI rendering is an optional paid extra.
  *Website: [struda.app](https://struda.app/)*

- **DatumGuard**
  Reopens generated DXF floor plans to check wall connections, room areas and dimensions against design requirements. A browser example compares a 300 mm gap with a closed perimeter.
  *Website: [datumguard-tjwnsdhfz.vercel.app](https://datumguard-tjwnsdhfz.vercel.app/try) · GitHub: [tjwnsdhfz/datumguard](https://github.com/tjwnsdhfz/datumguard)*

- **libdxfrw**
  Open-source C++ library for reading and writing DXF and DWG files, developed by LibreCAD contributors for reuse across CAD applications.
  *GitHub: [LibreCAD/libdxfrw](https://github.com/LibreCAD/libdxfrw)*

- **three-dxf**
  Browser-based DXF viewer built on Three.js for rendering 2D and 3D CAD drawings on the web.
  *GitHub: [gdsestimating/three-dxf](https://github.com/gdsestimating/three-dxf)*

- **ArchiPanel Studio**
  Local-first architectural presentation panel editor with millimetre-accurate PDF, raster, and PPTX export workflows and rule-based layout diagnostics.
  *Website: [archipanel-studio-mvp.netlify.app](https://archipanel-studio-mvp.netlify.app/) · GitHub: [tjwnsdhfz/archipanel-studio](https://github.com/tjwnsdhfz/archipanel-studio)*

- **dxf-json**
  JavaScript and TypeScript DXF parser that converts AutoCAD DXF files into structured JSON objects.
  *GitHub: [dotoritos-kim/dxf-json](https://github.com/dotoritos-kim/dxf-json)*

- **dxf-kit**
  Framework-agnostic browser DXF parser and renderer with drop-in components for React and Vue applications.
  *GitHub: [arbaev/dxf-kit](https://github.com/arbaev/dxf-kit)*

- **CGAL**
  Computational Geometry Algorithms Library providing C++ data structures and algorithms for meshes, triangulations, boolean operations, and surface reconstruction.
  *GitHub: [CGAL/cgal](https://github.com/CGAL/cgal)*

- **Manifold**
  Open-source geometry library focused on topological robustness and reliable boolean operations on 3D triangle meshes.
  *GitHub: [elalish/manifold](https://github.com/elalish/manifold)*

- **OpenVDB**
  Sparse volumetric data structure and C++ library for large-scale 3D spatial grids, point clouds, and mesh conversion.
  *GitHub: [AcademySoftwareFoundation/openvdb](https://github.com/AcademySoftwareFoundation/openvdb)*

- **freecad-mcp**
  Model Context Protocol server enabling AI assistants to inspect, create, and automate 3D CAD models in FreeCAD.
  *GitHub: [neka-nat/freecad-mcp](https://github.com/neka-nat/freecad-mcp)*

- **signage-spec-kit**
  MIT-licensed Python and JavaScript architectural signage specification toolkit with parametric DXF flange/mounting detail generator and viewing-distance letter-height calculator.
  *GitHub: [haloforgesigns-coder/signage-spec-kit](https://github.com/haloforgesigns-coder/signage-spec-kit)*

- **Diaz Editor**
  Desktop CAD for Windows and Linux aimed at self-employed builders and installers, with 2D and 3D floor plans, DXF import, and PDF and DXF export. Commercial one-time licence with a 14-day trial; files stay on the user's computer.
  *Website: [diazatlas.com](https://diazatlas.com/)*

- **Thermal Engineering MCP Server**
  This MIT-licensed project compares flange drilling patterns and exports R12 DXF geometry and bolt-hole coordinates for mechanical retrofit surveys. Its companion browser workbench helps HVAC teams record casing dimensions and pipe offsets for replacement coils when original drawings are missing.
  *Website: [wxjnhr.com](https://www.wxjnhr.com/en/flange-match-dxf.html) · GitHub: [ltt2003m-hash/thermal-engineering-mcp](https://github.com/ltt2003m-hash/thermal-engineering-mcp)*

- **dxf-check**
  Checks 2D DXF drawings of sheet-metal parts, such as steel connection plates and brackets, before laser or CNC cutting: open outlines, lines drawn twice, holes too small for the sheet, narrow webs and dimensions that don't match the drawn length. Runs in the browser without uploading the file, as a Python command and as an MCP server.
  *Website: [tunasahin.com](https://tunasahin.com/projects/dxf-check/) · GitHub: [tunassahin/dxf-check](https://github.com/tunassahin/dxf-check)*

- **Scale Converter**
  Free browser calculator for converting between architectural drawing scales and real dimensions. It accepts feet, inches and fractions, calculates print zoom and provides a printable check line to verify the scale of a plan.
  *Website: [scaleconverter.org](https://scaleconverter.org/architectural-scale-converter)*

- **Xiaoer Omia**
  Local Mac/Windows viewer for 2D DWG/DXF (layers, vector PDF), STEP, SKP, Rhino, GH, Blender & CDR without uploads; 5 shared pro files free, $19.90 once.
  *Website: [xiaoeromia.com](https://xiaoeromia.com/dwg-viewer)*

- **dxf-preflight**
  This offline Python CLI checks ASCII DXF drawings for open contours and duplicate cuts before laser cutting, CNC routing or waterjet cutting.
  *GitHub: [1Elona/dxf-preflight](https://github.com/1Elona/dxf-preflight)*

- **Caddis**
  Free (closed-source) viewer and editor for DWG and DXF drawings in the browser and on iPhone, iPad and Android, with measurement, markup and PDF export. Also opens IFC, STEP and STL models, and reads files on the device without uploading them.
  *Website: [getcaddis.com](https://www.getcaddis.com/)*

- **VA3CAD**
  Portable Windows x64 CAD editor that turns short English commands into editable furniture assemblies and mechanical parts. Its built-in parametric generators work offline and the editor exports STEP solids and STL meshes.
  *Website: [alex2823612312.github.io](https://alex2823612312.github.io/VA3CAD/) · GitHub: [ALEX2823612312/VA3CAD](https://github.com/ALEX2823612312/VA3CAD)*

- **BenchUp**
  Free, open-source (MIT) 3D modeling app in Rust for woodworking, cabinetry, and furniture design on Windows, macOS, Linux, and in the browser. Supports exact dimensions, wood joinery, cut lists, material and labor estimates, SketchUp (.skp) import, and Wavefront (.obj) export.
  *Website: [benchup.io](https://benchup.io) · GitHub: [zerobuck3d/benchup](https://github.com/zerobuck3d/benchup)*

- **acadrust**
  Rust library for reading and writing DXF (ASCII and binary) and native DWG files from R12 to R2018 and later, without an installed CAD application.
  *GitHub: [hakanaktt/acadrust](https://github.com/hakanaktt/acadrust)*

- **springrep**
  Exact boundary-representation (B-rep) geometry kernel in Rust with booleans, sweeps, fillets, exact measurement and STEP import and export, for building solid-modeling tools.
  *Website: [springcraft-ai.github.io](https://springcraft-ai.github.io/springrep/) · GitHub: [springcraft-ai/springrep](https://github.com/springcraft-ai/springrep)*

- **brep-conformance**
  Conformance suite that runs generated test cases against B-rep geometry kernels, including Open CASCADE and several Rust kernels, and publishes accuracy and speed results. Maintained by the developers of springrep, one of the kernels tested.
  *Website: [springcraft-ai.github.io](https://springcraft-ai.github.io/brep-conformance/) · GitHub: [springcraft-ai/brep-conformance](https://github.com/springcraft-ai/brep-conformance)*

- **truck**
  Modular CAD kernel in Rust that implements B-rep solids with NURBS geometry as a set of small crates, including meshing and WebGPU rendering.
  *GitHub: [ricosjp/truck](https://github.com/ricosjp/truck)*

- **monstertruck**
  Refactored, feature-expanded fork of the truck Rust CAD kernel providing modular crates for geometry, topology, meshing, rendering, and I/O.
  *GitHub: [virtualritz/monstertruck](https://github.com/virtualritz/monstertruck)*

- **curvo**
  NURBS curve and surface modeling library for Rust supporting interpolation, extrude, loft, sweep, revolve, closest-point queries, intersections, and arc-length division.
  *GitHub: [mattatz/curvo](https://github.com/mattatz/curvo)*

- **brepkit**
  Exact-geometry solid modeling kernel in Rust that compiles to WebAssembly (with a 2D sketch solver crate, `brepkit-sketch`) and can back brepjs in place of Open CASCADE. Licensed under AGPL-3.0.
  *GitHub: [andymai/brepkit](https://github.com/andymai/brepkit)*

- **4Lines**
  Proprietary browser CAD and light BIM for architectural plans, with a free plan: draws to scale or imports PDF, DXF, IFC and hand sketches, and produces 3D views, AI renders and PDF/DXF sheets from one editable model. Its remote MCP server lets AI agents draw, furnish, measure and check to-scale floor plans in meters or feet and inches, with no account needed to start.
  *Website: [4lines.ai](https://4lines.ai/) · GitHub: [4lines-ai/4lines-mcp](https://github.com/4lines-ai/4lines-mcp)*

## Revit Plugins & Extensions

- **pyRevit**
  A rapid-development environment for Autodesk Revit. Lets users create custom tools in IronPython or CPython with an extensive API.
  *GitHub: [pyrevitlabs/pyRevit](https://github.com/pyrevitlabs/pyRevit)*

- **RevitLookup**
  Interactive BIM database explorer for Revit. Inspects data of selected elements (parameters, properties) in real-time.
  *GitHub: [lookup-foundation/RevitLookup](https://github.com/lookup-foundation/RevitLookup)*

- **Rhino.Inside Revit**
  Embeds McNeel Rhino 3D and Grasshopper into Revit's environment, enabling seamless transfer of geometry and parameters.
  *GitHub: [mcneel/rhino.inside-revit](https://github.com/mcneel/rhino.inside-revit)*

- **IFC Exporter for Revit**
  The open-source IFC plugin used by Revit for improved IFC support (IFC2x3/IFC4).
  *GitHub: [Autodesk/revit-ifc](https://github.com/Autodesk/revit-ifc)*

- **Revit Add-in Manager**
  Revit utility for loading, running, and debugging add-ins without restarting the application.
  *GitHub: [chuongmep/RevitAddInManager](https://github.com/chuongmep/RevitAddInManager)*

- **Bowerbird**
  Revit 2025 plugin that dynamically compiles and reloads C# command files for add-in development.
  *GitHub: [ara3d/bowerbird](https://github.com/ara3d/bowerbird)*

- **sPrint**
  Chrome extension for batch-printing PDFs and downloading derivatives from Autodesk BIM 360 and Autodesk Construction Cloud.
  *GitHub: [PerkinsAndWill-IO/sPrint](https://github.com/PerkinsAndWill-IO/sPrint)*

- **Revit Database Explorer**
  Revit add-in for exploring the Revit database, with the ability to edit parameter values, query elements, run ad hoc C# scripts and visualize element geometry.
  *GitHub: [NeVeSpl/RevitDBExplorer](https://github.com/NeVeSpl/RevitDBExplorer)*

- **Revit Toolkit**
  Library providing a modern interface to the Revit API for add-in development in .NET.
  *GitHub: [Nice3point/RevitToolkit](https://github.com/Nice3point/RevitToolkit)*

- **Revit Templates**
  Project templates for creating Revit add-ins on .NET, with multi-target support for Revit API versions.
  *GitHub: [Nice3point/RevitTemplates](https://github.com/Nice3point/RevitTemplates)*

- **Model MCP**
  Open-source MCP server for Autodesk Revit 2022 to 2027 to read, check and change live models; actions are on by default, with one Undo entry per transactional model edit and a workstation read-only lock. Reviewed C# tools can be shared as `.mcptools.json` tool packs, and the add-in windows in Revit use the Model MCP Design Kit UI.
  *GitHub: [sharafutdinovdi/revit-model-mcp](https://github.com/sharafutdinovdi/revit-model-mcp)*

- **RayCAD**
  Revit plugin that automates MEPF tagging and annotation of shop drawings, placing consistent, non-overlapping tags that follow a firm's own standard. HVAC and piping today; Revit 2021 to 2027.
  *Website: [getraycad.com](https://getraycad.com/)*

- **RST**
  Revit add-in for building ribbon tabs from Revit's own commands and the commands of other add-ins, saved as profiles that a BIM manager can share and users load in one click. Supports Revit 2025 to 2027.
  *Website: [rst-c.designs-os.com](https://rst-c.designs-os.com/) · GitHub: [jedbjorn/rst-c](https://github.com/jedbjorn/rst-c)*

- **Gantt-It**
  Revit add-in that draws Gantt charts as native Revit legends in the project's own graphic styles, ready to place on sheets and regenerate when the schedule changes. Supports Revit 2025 to 2027.
  *Website: [gantt-it.designs-os.com](https://gantt-it.designs-os.com/) · GitHub: [jedbjorn/gantt-it](https://github.com/jedbjorn/gantt-it)*

- **Splash-It**
  Revit add-in that colors view tabs by the file they belong to and regroups scattered tabs, with separate palettes for project and family files. Supports Revit 2025 to 2027.
  *Website: [splash-it.designs-os.com](https://splash-it.designs-os.com/) · GitHub: [jedbjorn/splash-it](https://github.com/jedbjorn/splash-it)*

- **Drive It**
  Open-source MCP server and add-in for Autodesk Revit 2026 that lets MCP clients such as Claude and Codex work in the open Revit session, with a chosen workspace folder, one-time approval for anything outside it, and a receipt for every run. Early alpha.
  *Website: [drive-it.designs-os.com](https://drive-it.designs-os.com/) · GitHub: [jedbjorn/drive-it](https://github.com/jedbjorn/drive-it)*

- **zexus**
  Autodesk Revit AI agent and add-in combining an MCP server with dynamic C# execution against the Revit API.
  *GitHub: [QuanZ827/zexus](https://github.com/QuanZ827/zexus)*

- **MCP Server for Revit**
  Open-source Model Context Protocol server for interacting with Autodesk Revit models from AI assistants.
  *GitHub: [mcp-servers-for-revit/mcp-servers-for-revit](https://github.com/mcp-servers-for-revit/mcp-servers-for-revit)*

- **BIMwright**
  Open-source Model Context Protocol server for Autodesk Revit 2022 to 2027, enabling AI agents to inspect and modify Revit models.
  *GitHub: [bimwright/rvt-mcp](https://github.com/bimwright/rvt-mcp)*

- **revit-mcp-server**
  Open-source Model Context Protocol server providing 80+ AI automation tools for Autodesk Revit 2023 to 2026.
  *GitHub: [LuDattilo/revit-mcp-server](https://github.com/LuDattilo/revit-mcp-server)*

- **Horizun Revit MCP**
  Open-source (Apache-2.0) Windows MCP server and Revit add-in for Autodesk Revit 2023 to 2027 with 110 tools for architectural and structural modeling, sheets, model audits, quantities, Excel, Power BI and exports.
  *GitHub: [HorizunGroup/horizun-revit-mcp](https://github.com/HorizunGroup/horizun-revit-mcp)*

- **AEC Model Bridge**
  Open-source (GPL-3.0) MCP server and native Autodesk Revit add-in for live model inspection, automated QA checks and controlled AI-assisted parameter and element updates.
  *GitHub: [Sam-AEC/aec-model-bridge](https://github.com/Sam-AEC/aec-model-bridge)*

- **RevitMCP**
  Open-source pyRevit extension and Python MCP server exposing 46 tools over local stdio or a web UI for querying live Autodesk Revit sessions, elements and views from AI clients.
  *GitHub: [oakplank/RevitMCP](https://github.com/oakplank/RevitMCP)*

- **RevitCortex**
  Open-source pure-C# MCP server for Autodesk Revit 2023 to 2027 with 173 tools, typed errors, session state, dynamic tool discovery, IFC reconstruction and Power BI integration.
  *GitHub: [LuDattilo/RevitCortex](https://github.com/LuDattilo/RevitCortex)*

- **DynamoRevit**
  Dynamo plugin for Autodesk Revit and its library of Revit nodes, with a separate branch for each Revit version.
  *GitHub: [DynamoDS/DynamoRevit](https://github.com/DynamoDS/DynamoRevit)*

- **EF-Tools**
  Free pyRevit extension with more than 50 tools for everyday Revit workflows, mainly developed for Revit 2019 to 2023.
  *GitHub: [ErikFrits/EF-Tools](https://github.com/ErikFrits/EF-Tools)*

- **Cad Add-in Manager**
  Loads, runs and reloads .NET add-ins in AutoCAD and Civil 3D without restarting the application, for developers testing add-in code.
  *GitHub: [chuongmep/CadAddinManager](https://github.com/chuongmep/CadAddinManager)*

- **Navisworks Add-in Manager**
  Loads, runs and reloads .NET add-ins in Navisworks without restarting the application, for developers testing add-in code.
  *GitHub: [chuongmep/NavisAddinManager](https://github.com/chuongmep/NavisAddinManager)*

- **OpenMEP**
  Package of MEP components and Dynamo nodes for Revit covering pipes, ducts, fittings, valves and electrical equipment, aimed at automating MEP design and calculation.
  *GitHub: [chuongmep/OpenMEP](https://github.com/chuongmep/OpenMEP)*

- **BIMproxy**
  Open-source (Apache-2.0) MCP server and add-in for Autodesk Revit 2024 to 2027 that lets Claude and other AI assistants read, model and document the open model. Anonymization is on by default and every write is verified and undoable.
  *Website: [bimproxy.com](https://bimproxy.com/) · GitHub: [bimproxy/bimproxy-mcp](https://github.com/bimproxy/bimproxy-mcp)*

- **Revit Skills**
  Collection of AI coding agent skills for Autodesk Revit add-in development workflows.
  *GitHub: [Nice3point/revit-skills](https://github.com/Nice3point/revit-skills)*

- **ISO 19650 Revit Sheet Naming Templates & QA CLI**
  MIT-licensed ISO 19650-2 Revit sheet naming templates, starter `.xlsx` schedules (Architectural Sheet Index, Door/Window Hardware, MEP Equipment), and a zero-dependency Python Pre-Flight QA CLI validator.
  *Website: [sheetbridge.berylapps.com](https://sheetbridge.berylapps.com/tools/iso-19650-naming-validator/) · GitHub: [berylapps/iso-19650-revit-naming-templates](https://github.com/berylapps/iso-19650-revit-naming-templates)*

## Simulation & Analysis

- **EnergyPlus**
  The DOE's flagship whole-building energy simulation engine. Models heating/cooling loads, HVAC systems, and energy consumption.
  *GitHub: [NatLabRockies/EnergyPlus](https://github.com/NatLabRockies/EnergyPlus)*

- **OpenStudio**
  A cross-platform collection of tools for whole-building energy modeling that sits on top of EnergyPlus.
  *GitHub: [NatLabRockies/OpenStudio](https://github.com/NatLabRockies/OpenStudio)*

- **Ladybug Tools**
  Suite of open-source environmental analysis tools connecting CAD modeling to physics engines (e.g., Ladybug for solar analysis, Honeybee for energy/daylight).
  *GitHub: [ladybug-tools/ladybug](https://github.com/ladybug-tools/ladybug)*

- **Radiance**
  Industry-standard lighting simulation suite for evaluating daylight and electric lighting, producing accurate luminance values.
  *GitHub: [LBNL-ETA/Radiance](https://github.com/LBNL-ETA/Radiance)*

- **OpenFOAM**
  Computational fluid dynamics (CFD) toolkit for airflow and thermal simulations.
  *GitHub: [OpenFOAM/OpenFOAM-dev](https://github.com/OpenFOAM/OpenFOAM-dev)*

- **OpenSees**
  Open System for Earthquake Engineering Simulation. Framework for structural FEA and seismic simulation of structures.
  *GitHub: [OpenSees/OpenSees](https://github.com/OpenSees/OpenSees)*

- **HVACLogic**
  Deterministic, 100% client-side engineering calculation suite for building science, duct aerodynamics, cooling loads, and heat pump sizing.
  *GitHub: [miadsaadidi/hvaclogic](https://github.com/miadsaadidi/hvaclogic)*

- **bim2sim**
  Python library that maps IFC BIM data into simulation models for building performance and HVAC, with basic methods for CFD and life-cycle assessment.
  *GitHub: [BIM2SIM/bim2sim](https://github.com/BIM2SIM/bim2sim)*

- **honeybee-energy**
  Honeybee extension for defining building energy properties and translating building models for EnergyPlus and OpenStudio simulation.
  *GitHub: [ladybug-tools/honeybee-energy](https://github.com/ladybug-tools/honeybee-energy)*

- **Dragonfly Core**
  Python libraries for creating and editing large-scale building models using the Dragonfly schema, with extensions for environmental simulation.
  *GitHub: [ladybug-tools/dragonfly-core](https://github.com/ladybug-tools/dragonfly-core)*

- **honeybee-radiance**
  Honeybee extension for daylight and radiation simulation with Radiance.
  *GitHub: [ladybug-tools/honeybee-radiance](https://github.com/ladybug-tools/honeybee-radiance)*

- **Awatif**
  Browser-based structural analysis and design toolset with finite-element analysis, Eurocode checks, and report generation.
  *GitHub: [madil4/awatif](https://github.com/madil4/awatif)*

- **Pynite**
  Python library for elastic 3D structural finite element analysis.
  *GitHub: [JWock82/Pynite](https://github.com/JWock82/Pynite)*

- **anaStruct**
  Python library for analyzing 2D frames and trusses, computing bending moments, shear and axial forces, and displacements.
  *GitHub: [anastruct/anaStruct](https://github.com/anastruct/anaStruct)*

- **XC**
  Open-source finite element analysis program for civil engineering structures, with Python scripting.
  *GitHub: [xcfem/xc](https://github.com/xcfem/xc)*

- **Sinergym**
  Gymnasium-based interface to building simulation engines such as EnergyPlus, for testing reinforcement learning and custom controllers on building models.
  *GitHub: [ugr-sail/sinergym](https://github.com/ugr-sail/sinergym)*

- **OpenDSM**
  Python library, formerly OpenEEmeter, for calculating metered energy savings in buildings.
  *GitHub: [opendsm/opendsm](https://github.com/opendsm/opendsm)*

- **EngineeringPaper.xyz**
  Web app for engineering calculations with automatic unit checking, plotting and equation solving, run locally in the browser.
  *GitHub: [mgreminger/EngineeringPaper.xyz](https://github.com/mgreminger/EngineeringPaper.xyz)*

- **CalculiX**
  Free finite element program for linear and nonlinear structural, dynamic and thermal analysis, with Abaqus-compatible input.
  *Website: [calculix.de](https://www.calculix.de/)*

- **Code_Aster**
  Open-source finite element solver from EDF for structural mechanics, thermomechanics and nonlinear analysis.
  *Website: [code-aster.org](https://code-aster.org/)*

- **OpenGeoSys**
  Open-source multiphysics simulator for thermo-hydro-mechanical-chemical processes in porous and fractured media.
  *GitHub: [ufz/ogs](https://github.com/ufz/ogs)*

- **OpenSeesPy**
  Python interface to the OpenSees structural and geotechnical simulation framework.
  *GitHub: [zhuminjie/OpenSeesPy](https://github.com/zhuminjie/OpenSeesPy)*

- **sectionproperties**
  Python package for analyzing arbitrary structural cross-sections, computing section properties, warping and stresses.
  *GitHub: [robbievanleeuwen/section-properties](https://github.com/robbievanleeuwen/section-properties)*

- **OpenQuake Engine**
  Seismic hazard and risk analysis engine from the Global Earthquake Model Foundation.
  *GitHub: [gem/oq-engine](https://github.com/gem/oq-engine)*

- **GeoEq**
  Python workflow for onshore geotechnical analysis, including soil classification, SPT and CPT interpretation, foundation design and liquefaction.
  *GitHub: [geoeq/geoeq](https://github.com/geoeq/geoeq)*

- **groundhog**
  Python library for geotechnical engineering covering site investigation data, foundation design and soil profile analysis.
  *GitHub: [snakesonabrain/groundhog](https://github.com/snakesonabrain/groundhog)*

- **geolysis**
  Python package for geotechnical analysis, including soil classification, SPT corrections and bearing capacity.
  *GitHub: [patrickboateng/geolysis](https://github.com/patrickboateng/geolysis)*

- **pygef**
  Python parser and analysis tools for CPT and borehole files (GEF and XML) from geotechnical site investigations.
  *GitHub: [cemsbv/pygef](https://github.com/cemsbv/pygef)*

- **SUMO**
  Microscopic multi-modal traffic simulation package for modeling urban and highway networks.
  *GitHub: [eclipse-sumo/sumo](https://github.com/eclipse-sumo/sumo)*

- **MATSim**
  Agent-based framework for large-scale transport simulation and travel demand modeling.
  *GitHub: [matsim-org/matsim-libs](https://github.com/matsim-org/matsim-libs)*

- **AequilibraE**
  Python package for transportation modeling, with network editing, traffic assignment and a QGIS plugin.
  *GitHub: [AequilibraE/aequilibrae](https://github.com/AequilibraE/aequilibrae)*

- **EPA SWMM**
  EPA's Storm Water Management Model for simulating runoff, stormwater, wastewater and combined sewer systems. The repository is archived but the model remains widely used.
  *GitHub: [USEPA/Stormwater-Management-Model](https://github.com/USEPA/Stormwater-Management-Model)*

- **PySWMM**
  Python interface to EPA SWMM for stepping through stormwater simulations and controlling hydraulic elements.
  *GitHub: [pyswmm/pyswmm](https://github.com/pyswmm/pyswmm)*

- **EPANET**
  Hydraulic and water quality solver for pressurized water distribution networks.
  *GitHub: [OpenWaterAnalytics/EPANET](https://github.com/OpenWaterAnalytics/EPANET)*

- **WNTR**
  Python package from the EPA for simulating and analyzing the resilience of water distribution networks.
  *GitHub: [USEPA/WNTR](https://github.com/USEPA/WNTR)*

- **MODFLOW 6**
  USGS modular hydrologic model for simulating groundwater flow and transport.
  *GitHub: [MODFLOW-ORG/modflow6](https://github.com/MODFLOW-ORG/modflow6)*

- **FloPy**
  Python package for creating, running and post-processing MODFLOW-based groundwater models.
  *GitHub: [modflowpy/flopy](https://github.com/modflowpy/flopy)*

- **HEC-RAS**
  Free river hydraulic modeling software from the US Army Corps of Engineers.
  *Website: [hec.usace.army.mil](https://www.hec.usace.army.mil/software/hec-ras/)*

- **HEC-HMS**
  Free hydrologic modeling software from the US Army Corps of Engineers.
  *Website: [hec.usace.army.mil](https://www.hec.usace.army.mil/software/hec-hms/)*

- **QSDsan**
  Python package for quantitative sustainable design of sanitation and resource recovery systems, with process modeling and life cycle assessment.
  *GitHub: [QSD-Group/QSDsan](https://github.com/QSD-Group/QSDsan)*

- **Engineering on Web FEA**
  Free browser-based finite element solver for 2D and 3D structural, thermal, fluid and electromagnetic problems, including coupled physics, with WebGPU acceleration and a CPU fallback.
  *Website: [engineeringonweb.com](https://engineeringonweb.com/fea/)*

- **AgentFEM**
  Python finite-element platform for structural and thermal analysis, with editable models, command-line workflows and result verification for engineering studies. Runs locally on FEniCSx and can be operated by compatible AI agents.
  *GitHub: [haoming-luo/agentfem](https://github.com/haoming-luo/agentfem)*

- **EPW.tools**
  Web service, API and MCP server that generates EnergyPlus weather files (EPW, DDY, STAT) and ASHRAE design conditions for any coordinates: actual years from 1990, typical years and future climate to 2100.
  *Website: [epw.tools](https://epw.tools/) · GitHub: [carlobianchi89/epwtools-python](https://github.com/carlobianchi89/epwtools-python)*

- **ecverify**
  Python library and CLI for clause-cited Eurocode structural and geotechnical verification (EN 1990, 1992, 1993, 1995, 1997, 1998) with National Annex presets and HTML/SVG calculation reports.
  *GitHub: [arbersofta2-debug/ecverify](https://github.com/arbersofta2-debug/ecverify)*

- **energie-batiment-fr**
  Python library and MCP server covering French building regulations: décret tertiaire, décret BACS, CEE déstratification (BAT-TH-142), DPE location and regulatory deadlines (MIT). Useful for French compliance energy workflows and for AI agents that need to run these calculations.
  *GitHub: [joseph262626/energie-batiment-fr](https://github.com/joseph262626/energie-batiment-fr)*

- **MomenTUM**
  Java framework for agent-based pedestrian simulation in buildings and urban spaces, developed at TU Munich's Chair of Computational Modeling and Simulation.
  *GitHub: [tumcms/MomenTUM](https://github.com/tumcms/MomenTUM)*

## Energy & Sustainability

- **Calc**
  Revit-based workflow for assessing the environmental impact of early building designs using material assemblies and life-cycle calculations.
  *GitHub: [herzogdemeuron/calc](https://github.com/herzogdemeuron/calc)*

- **IfcLCA**
  Open-source application that analyzes building life-cycle impacts from IFC models using environmental impact data and exports results back into IFC.
  *GitHub: [IfcLCA/IfcLCA](https://github.com/IfcLCA/IfcLCA)*

- **LCAx**
  Open data format and validator for exchanging life-cycle assessment results, environmental product declarations, and assemblies.
  *GitHub: [ocni-dtu/lcax](https://github.com/ocni-dtu/lcax)*

- **openLCA**
  Open-source life cycle assessment and footprint software.
  *GitHub: [GreenDelta/olca-app](https://github.com/GreenDelta/olca-app)*

- **Brightway**
  Open-source Python framework for life cycle inventory and environmental impact assessment.
  *Website: [docs.brightway.dev](https://docs.brightway.dev/en/latest/)*

- **Construction R-value Calculator**
  Browser-based calculator for construction R-values of walls, roofs and floors to New Zealand's H1/AS1 6th edition, using the NZS 4214 isothermal planes method and the Appendix E slab-on-ground tables. Shows every calculation step and a section drawing, and exports a PDF report.
  *Website: [rvalue.ezbuild.co.nz](https://rvalue.ezbuild.co.nz/)*

- **EnergyPlus MCP**
  Open-source Model Context Protocol server from LBNL enabling AI assistants and applications to interact programmatically with EnergyPlus building energy simulations.
  *GitHub: [LBNL-ETA/EnergyPlus-MCP](https://github.com/LBNL-ETA/EnergyPlus-MCP)*

- **fenestration-code-tools**
  TypeScript library of window code checks for US projects: IRC R310 egress clear opening, California Title 24 (2025) window U-factor and SHGC limits by ZIP code, and U-factor, R-value and design-pressure unit conversions. Each value is tested against its source data file; MIT licensed.
  *Website: [nexwd.com](https://nexwd.com/en/tools) · GitHub: [aigoup/fenestration-code-tools](https://github.com/aigoup/fenestration-code-tools)*

- **Dew Point Calculator**
  Browser-based calculator that works out the dew point from air temperature and relative humidity, in °C or °F, and compares it with the temperature of a wall, window or pipe to show whether water can form there. Shows the formula and its source.
  *Website: [traqxsoftware.com](https://traqxsoftware.com/dew-point-calculator)*

## Parametric & Computational Design

- **Dynamo**
  Open-source visual programming platform for design automation. Popular for generative design and automating repetitive tasks in BIM.
  *GitHub: [DynamoDS/Dynamo](https://github.com/DynamoDS/Dynamo)*

- **COMPAS**
  Python-based computational framework for architecture, engineering, and digital fabrication.
  *GitHub: [compas-dev/compas](https://github.com/compas-dev/compas)*

- **Rhino.Compute**
  REST geometry server based on the Rhino 3D geometry kernel. Allows programmatic, headless access to Rhino's modeling capabilities.
  *GitHub: [mcneel/compute.rhino3d](https://github.com/mcneel/compute.rhino3d)*

- **Bonsai (formerly BlenderBIM)**
  Blender add-on for BIM workflows, supporting IFC import/export and parametric modeling.
  *GitHub: [IfcOpenShell/IfcOpenShell](https://github.com/IfcOpenShell/IfcOpenShell/tree/HEAD/src/bonsai)*

- **Polygonjs**
  Node-based WebGL design tool for creating interactive 3D experiences and digital twins without coding.
  *GitHub: [polygonjs/polygonjs](https://github.com/polygonjs/polygonjs)*

- **COMPAS Wood**
  COMPAS-based tools for generating timber joints and working with timber fabrication geometry.
  *GitHub: [petrasvestartas/compas_wood](https://github.com/petrasvestartas/compas_wood)*

- **Geospiza**
  .NET library and Grasshopper plugin for evolutionary algorithms in architectural and engineering design.
  *GitHub: [TheVessen/geospiza](https://github.com/TheVessen/geospiza)*

- **D2P Components**
  Grasshopper plugin for organizing parametric building components, their properties, instances, and parent-child relationships.
  *GitHub: [design-to-production/D2P-Components](https://github.com/design-to-production/D2P-Components)*

- **HYWE**
  Open computational design environment for generating and analyzing early-stage architectural layouts and massing from spatial programs and constraints.
  *GitHub: [vykrum/Hywe](https://github.com/vykrum/Hywe)*

- **Cordyceps**
  Model Context Protocol server for Rhino 8 and Grasshopper that lets AI agents place, wire and group Grasshopper components and manage Rhino layers and geometry.
  *GitHub: [brookstalley/cordyceps](https://github.com/brookstalley/cordyceps)*

- **brepjs**
  TypeScript B-Rep CAD library backed by OpenCascade for creating exact solids, with BIM packages for IFC4-aligned parametric building elements.
  *Website: [brepjs.dev](https://brepjs.dev/) · GitHub: [andymai/brepjs](https://github.com/andymai/brepjs)*

- **JSCAD**
  Modular browser and CLI toolkit for creating parametric 2D and 3D CAD designs in JavaScript, with DXF, STL, and OBJ export.
  *Website: [openjscad.xyz](https://openjscad.xyz/) · GitHub: [jscad/OpenJSCAD.org](https://github.com/jscad/OpenJSCAD.org)*

- **MCP4Rhino**
  Open-source Model Context Protocol plugin for Rhino 8 on Windows and macOS that lets AI assistants such as Claude and Cursor create, edit and inspect models, build Grasshopper definitions, and run clash checks.
  *Website: [mcp4rhino.mintlify.app](https://mcp4rhino.mintlify.app/) · GitHub: [isque03/mcp4rhino](https://github.com/isque03/mcp4rhino)*

- **MantisCAD Review**
  Open-source viewer for comparing signed design revisions in a browser, including a facade example with six and nine bays across the same 18 m span. A Windows beta for Rhino 8 and Grasshopper captures geometry and parameter values for local review.
  *Website: [tomeido.github.io](https://tomeido.github.io/mantis-cad/) · GitHub: [tomeido/mantis-cad](https://github.com/tomeido/mantis-cad)*

- **build123d**
  Python B-rep CAD programming library built on Open CASCADE for parametric 2D and 3D modeling using builder contexts and algebraic expressions.
  *GitHub: [build123d/build123d](https://github.com/build123d/build123d)*

- **Grasshopper Site Ranker**
  16-stage Rhino and Grasshopper definition for housing site planning, density, sunlight, and view tradeoffs, with an interactive browser preview and agent skill.
  *Website: [tjwnsdhfz.github.io](https://tjwnsdhfz.github.io/grasshopper-site-ranker/) · GitHub: [tjwnsdhfz/grasshopper-site-ranker](https://github.com/tjwnsdhfz/grasshopper-site-ranker)*

- **Rhino MCP**
  Model Context Protocol server for AI-assisted architectural modeling in Rhino 8 across Claude, Codex, Gemini, and local LLM clients.
  *GitHub: [tanishqbhattad/rhino-mcp](https://github.com/tanishqbhattad/rhino-mcp)*

- **Recessed Lighting Layout Calculator**
  This browser tool draws a grid of recessed lights from room dimensions and a chosen number of rows and columns, helping designers compare wall offsets, fixture spacing and individual light coordinates on a ceiling plan.
  *Website: [airsurferhome.com](https://airsurferhome.com/blogs/news/recessed-lighting-layout-calculator)*

- **VA3dCAD Furniture**
  Generates parametric wardrobes in a browser or Node.js and exports IFC4 files. A movable shelf lets users compare face contact with solid overlap and test how a BIM viewer imports the resulting geometry.
  *Website: [alex2823612312.github.io](https://alex2823612312.github.io/va3dcad-furniture/) · GitHub: [ALEX2823612312/va3dcad-furniture](https://github.com/ALEX2823612312/va3dcad-furniture)*

- **IfcInfraToolKit**
  Prototype Dynamo node libraries for interactively creating and modifying IFC4x3 infrastructure models.
  *GitHub: [tumcms/IfcInfraToolKit](https://github.com/tumcms/IfcInfraToolKit)*

## IoT & Smart Buildings

- **Home Assistant**
  Platform for smart home automation and IoT device integration with a focus on local control and privacy.
  *GitHub: [home-assistant/core](https://github.com/home-assistant/core)*

- **openHAB**
  Vendor-agnostic open-source software for integrating and controlling smart building devices.
  *GitHub: [openhab/openhab-addons](https://github.com/openhab/openhab-addons)*

- **Eclipse VOLTTRON**
  Platform for distributed sensing and control of building systems. Provides services to collect real-time data from building equipment.
  *GitHub: [VOLTTRON/volttron](https://github.com/VOLTTRON/volttron)*

- **EdgeX Foundry**
  Modular IoT platform for managing sensors and data in smart buildings.
  *GitHub: [edgexfoundry/edgex-go](https://github.com/edgexfoundry/edgex-go)*

- **ThingsBoard**
  Open-source IoT platform for device management, data visualization, and analytics.
  *GitHub: [thingsboard/thingsboard](https://github.com/thingsboard/thingsboard)*

- **Google Digital Buildings**
  Uniform schema and toolset for representing structured information about buildings and their installed equipment.
  *GitHub: [google/digitalbuildings](https://github.com/google/digitalbuildings)*

- **Brick Schema**
  Open-source uniform metadata schema for efficiently representing metadata in buildings.
  *GitHub: [BrickSchema/Brick](https://github.com/BrickSchema/Brick)*

- **BACnet Stack**
  Open-source C protocol stack implementing the ASHRAE 135 BACnet standard for building automation and control networks, covering HVAC, lighting, access control, and fire detection systems.
  *GitHub: [bacnet-stack/bacnet-stack](https://github.com/bacnet-stack/bacnet-stack)*

- **BAC0**
  Python library built on BACpypes3 for scripting, testing, and commissioning BACnet building automation networks and HVAC controllers.
  *GitHub: [ChristianTremblay/BAC0](https://github.com/ChristianTremblay/BAC0)*

- **open62541**
  Open-source C implementation of the OPC UA (IEC 62541) protocol for integrating building management systems, MEP equipment, and industrial facility data.
  *Website: [open62541.org](https://open62541.org/) · GitHub: [open62541/open62541](https://github.com/open62541/open62541)*

- **Matter**
  Open-source connectivity standard and reference SDK from the Connectivity Standards Alliance for interoperable smart home and smart building devices over IP.
  *GitHub: [project-chip/connectedhomeip](https://github.com/project-chip/connectedhomeip)*

- **ioBroker**
  Open-source IoT and building automation platform written in Node.js with a modular adapter ecosystem for integrating smart building devices and protocols.
  *Website: [iobroker.com](https://www.iobroker.com/) · GitHub: [ioBroker/ioBroker](https://github.com/ioBroker/ioBroker)*

- **FUXA**
  Web-based SCADA, HMI, and BMS dashboard software with built-in BACnet, Modbus, OPC UA, and MQTT drivers for monitoring and controlling building and industrial systems.
  *Website: [frangoteam.org](https://frangoteam.org/) · GitHub: [frangoteam/FUXA](https://github.com/frangoteam/FUXA)*

- **Node-OPCUA**
  TypeScript and Node.js implementation of the OPC UA protocol for building clients and servers that integrate with MEP equipment and facility management systems.
  *GitHub: [node-opcua/node-opcua](https://github.com/node-opcua/node-opcua)*

- **node-modbus-serial**
  Pure JavaScript implementation of Modbus RTU and TCP for Node.js, used to communicate with HVAC controllers, energy meters, and building automation devices.
  *GitHub: [yaacov/node-modbus-serial](https://github.com/yaacov/node-modbus-serial)*

## Facility & Asset Management

- **Condo**
  Open-source property management SaaS for tracking maintenance tickets, resident contacts, and fee payments.
  *GitHub: [open-condo-software/condo](https://github.com/open-condo-software/condo)*

- **Atlas CMMS**
  Self-hosted Computerized Maintenance Management System. Allows teams to schedule work orders and manage inventory.
  *GitHub: [Grashjs/cmms](https://github.com/Grashjs/cmms)*

- **FieldServiceScout**
  Independent comparisons of field-service management software for trade shops, including features and modeled true cost.
  *Website: [fieldservicescout.com](https://www.fieldservicescout.com/)*

- **BigPlanner Partners Facilities Operations Resources**
  Facilities teams can estimate monthly tenant enquiry hours, document maintenance requests and plan a single-building service desk pilot. The collection includes editable workbooks for recording approved answers and handing over open requests between shifts.
  *Website: [bigplanner.co.kr](https://bigplanner.co.kr/fire-safety-ai/en/resources/) · GitHub: [0chul/bigplanner](https://github.com/0chul/bigplanner)*

## Generative Design

- **Anton**
  Generative design framework for Blender leveraging topology optimization as a form-finding method.
  *GitHub: [senthurayyappan/anton](https://github.com/senthurayyappan/anton)*

- **Design Explorer**
  Web application for exploring multi-dimensional design spaces, used to visualize options from parametric studies.
  *GitHub: [tt-acm/DesignExplorer](https://github.com/tt-acm/DesignExplorer)*

- **Ritn3D**
  AI floor plan to 3D interior model converter. Auto-detects walls, doors, windows, and rooms from architectural PDFs (AutoCAD, Revit, ArchiCAD, SketchUp exports), scanned blueprints, or phone-camera photos; generates a walkable 3D interior in under 2 minutes with drag-and-drop furniture and GLB / STL export.
  *Website: [ritn3d.com](https://www.ritn3d.com)*

- **FitsTheRoom**
  Bathroom, half-bath, walk-in closet, laundry and reach-in closet layouts generated for an exact room size, drawn to scale and checked against IRC clearances (R307, P2708), with failing layouts shown alongside the fix. Its inch-by-inch bathroom size results are published as a CC0 dataset.
  *Website: [fitstheroom.com](https://fitstheroom.com/)*

- **CADAM**
  Open-source text-to-CAD web application for generating and iterating on parametric 3D models from natural language prompts.
  *GitHub: [Adam-CAD/CADAM](https://github.com/Adam-CAD/CADAM)*

## ArchViz & Rendering

- **BlendLuxCore**
  Physically based rendering engine integration for Blender supporting spectral light transport, caustics, and architectural visualization workflows.
  *GitHub: [LuxCoreRender/BlendLuxCore](https://github.com/LuxCoreRender/BlendLuxCore)*

- **Blender MCP**
  Model Context Protocol server and Blender addon enabling AI assistants to inspect, model, shade, and render 3D scenes in Blender.
  *GitHub: [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender)*

- **Blender Skills**
  Collection of AI agent skills for Blender modeling, geometry nodes, materials, and rendering workflows across Claude Code, Codex, and Gemini CLI.
  *GitHub: [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills)*

- **Unreal MCP**
  Model Context Protocol server and Unreal Editor plugin enabling AI assistants to build, light, and automate scenes in Unreal Engine 5.
  *GitHub: [ChiR24/Unreal_mcp](https://github.com/ChiR24/Unreal_mcp)*

- **GetFacade**
  Redesigns a building exterior on its own photo with real manufacturer products, then prices it and documents it in a PDF album.
  *Website: [getfacade.ai](https://getfacade.ai/)*

- **arQd Render**
  Web service that renders IFC, DXF, 3DS or FBX building models into walkthrough videos, with sample frames approved before the final render. Commercial: free watermarked 10-second tests, paid 30-second videos.
  *Website: [arqd.cl](https://www.arqd.cl/en/render/)*

## Construction Automation & Robotics

- **ROS 2 (Robot Operating System)**
  Open-source robotics middleware and toolkit, used in AEC to prototype construction robots and automation equipment.
  *GitHub: [ros2/ros2](https://github.com/ros2/ros2)*

- **Gazebo Simulator**
  High-fidelity 3D robotics simulator used to test construction robotics or automated equipment virtually.
  *GitHub: [gazebosim/gz-sim](https://github.com/gazebosim/gz-sim)*

- **Open-RMF (Robotics Middleware Framework)**
  Open-source framework for managing heterogeneous robot fleets and integrating them with building infrastructure such as elevators, automatic doors, workcells, and multi-floor facility maps.
  *Website: [open-rmf.org](https://www.open-rmf.org/) · GitHub: [open-rmf/rmf](https://github.com/open-rmf/rmf)*

- **ros2_control**
  Real-time hardware interface and controller framework for ROS 2, used to control actuators, robotic arms, and mobile bases in construction robotics and automated fabrication systems.
  *Website: [control.ros.org](https://control.ros.org/) · GitHub: [ros-controls/ros2_control](https://github.com/ros-controls/ros2_control)*

## AI & Automation for AECO

- **DDC Skills Collection for AI Coding Assistants**
  Collection of skills for AI coding assistants to automate construction workflows, including BIM analysis, cost estimation, scheduling, document processing, and reporting.
  *GitHub: [datadrivenconstruction/DDC_Skills_for_AI_Agents_in_Construction](https://github.com/datadrivenconstruction/DDC_Skills_for_AI_Agents_in_Construction)*

- **IDS MCP Server**
  Model Context Protocol server for creating, validating, and managing buildingSMART Information Delivery Specification (IDS) files.
  *GitHub: [vinnividivicci/ifc-ids-mcp](https://github.com/vinnividivicci/ifc-ids-mcp)*

- **ARAI**
  Browser-based AI engineering agent for architects and construction designers that works on the user's own DWG, DXF or PDF drawings from plain-language tasks. It explains drawing contents, calculates room areas into a schedule, edits drawings, publishes layouts as an ordered PDF drawing set, and answers building-code questions with document and clause references.
  *Website: [arai.build](https://arai.build/en)*

- **AEC Pilot**
  Add-in that runs a local MCP server inside Revit, AutoCAD, Civil 3D, Advance Steel, Navisworks, Inventor, Fusion, 3ds Max and Robot Structural Analysis, so Claude, ChatGPT, Cursor or any MCP client can read and edit the open model. Commercial, with a 14-day free trial.
  *Website: [aecpilot.com](https://www.aecpilot.com/) · GitHub: [halismertkaraman/aec-pilot-mcp](https://github.com/halismertkaraman/aec-pilot-mcp)*

- **P&ID to Knowledge Graph**
  Claude Code skill and Python toolkit that extracts equipment, piping topology, ISA-5.1 instruments and control loops from digital or scanned P&ID and PFD PDFs into a DEXPI-aligned knowledge graph in JSON and DuckDB.
  *GitHub: [ScottDuncanAI/PID-to-Knowledge-Graph](https://github.com/ScottDuncanAI/PID-to-Knowledge-Graph)*

- **Public Chemical Manufacturing Datasets**
  Curated index of publicly downloadable P&ID and engineering drawing packages from permitted water and wastewater treatment facilities, alongside industrial process time-series datasets for testing engineering AI tools.
  *GitHub: [ScottDuncanAI/public-chemical-manufacturing-datasets](https://github.com/ScottDuncanAI/public-chemical-manufacturing-datasets)*

- **Claude PFD Generator**
  Claude skill that generates editable SVG process flow diagrams with equipment, process streams, instrumentation and control loops from plain-language process descriptions.
  *GitHub: [ScottDuncanAI/claude-manufacturing-skills](https://github.com/ScottDuncanAI/claude-manufacturing-skills)*

- **UNION MCP BIM Server**
  Local MCP server built into UNION (`UNION.exe --mcp` over stdio, enabled by default on licensed Windows installs) so Claude Desktop, Claude Code, Codex, Cursor, Antigravity, Gemini CLI or any MCP client can read and edit live BIM models through 213+ native tools, 82 one-line ops, confirmed-solid clash checks, Albatross parametric graphs, and 1,034 live-verified drafting jobs. Commercial Private Practice Beta on 64-bit Windows, with free research licences for AI labs, universities and researchers.
  *Website: [unionbim.com](https://www.unionbim.com/) · GitHub: [bim-door/bim-door](https://github.com/bim-door/bim-door)*

- **ArchitecturesAI**
  Browser-based AI rendering tool that turns a text prompt, sketch, floor plan or site photo into a photorealistic architectural render, with separate tools for interiors, exteriors, landscape and virtual staging. Freemium: one free render, then paid plans.
  *Website: [architecturesai.com](https://architecturesai.com/)*

- **DC Hub**
  Orchestration layer for data center and energy intelligence, exposed as a remote MCP server that starts from an `execute_plan` tool for data center site selection questions. Covers data center and colocation facilities, power grid and interconnection queues, fiber, electricity prices and the Data Center Power Index (DCPI).
  *Website: [dchub.cloud](https://dchub.cloud/)*

- **cad2data**
  Conversion pipeline and importers for turning Revit, IFC, DWG and DGN files into structured datasets (XLSX, CSV, DAE) for quantity takeoff, cost estimation and automated BIM workflows.
  *GitHub: [datadrivenconstruction/cad2data-Revit-IFC-DWG](https://github.com/datadrivenconstruction/cad2data-Revit-IFC-DWG)*

- **QGIS MCP**
  Model Context Protocol server connecting QGIS Desktop to AI agents for project and layer manipulation, processing algorithm execution and PyQGIS scripting.
  *GitHub: [jjsantos01/qgis_mcp](https://github.com/jjsantos01/qgis_mcp)*

- **FreeCAD AI**
  AI-powered workbench for FreeCAD providing Model Context Protocol integration and agentic 3D CAD modeling workflows.
  *GitHub: [ghbalf/freecad-ai](https://github.com/ghbalf/freecad-ai)*

- **MCP4IFC**
  Model Context Protocol server connecting large language models to IFC-based BIM authoring and editing in Blender through the Bonsai add-on and IfcOpenShell.
  *GitHub: [Show2Instruct/ifc-bonsai-mcp](https://github.com/Show2Instruct/ifc-bonsai-mcp)*

- **OpenStudio MCP**
  Model Context Protocol server and skills collection from NREL for creating, modifying and running OpenStudio building energy simulations via natural language.
  *GitHub: [NatLabRockies/openstudio-mcp](https://github.com/NatLabRockies/openstudio-mcp)*

- **StructureClaw**
  Open-source AI-assisted structural engineering workspace for drafting, analyzing, validating and code-checking structural models from natural-language prompts.
  *Website: [structureclaw.com](https://structureclaw.com/) · GitHub: [structureclaw/structureclaw](https://github.com/structureclaw/structureclaw)*

- **ifcMCP**
  Model Context Protocol server for querying IFC entities, properties, spatial hierarchy and wall openings from large language models.
  *GitHub: [smartaec/ifcMCP](https://github.com/smartaec/ifcMCP)*

- **Speckle MCP**
  Model Context Protocol server for listing projects, inspecting model versions and querying objects and properties in Speckle.
  *GitHub: [bimgeek/speckle-mcp](https://github.com/bimgeek/speckle-mcp)*

- **APS AEC Data Model MCP**
  Official Autodesk Platform Services .NET MCP server for querying the AEC Data Model API, filtering elements by category and rendering models in the Viewer.
  *GitHub: [autodesk-platform-services/aps-aecdm-mcp-dotnet](https://github.com/autodesk-platform-services/aps-aecdm-mcp-dotnet)*

- **ifcopenshell-mcp**
  Model Context Protocol server built on IfcOpenShell for querying, validating and converting IFC models through natural language.
  *GitHub: [Daviidro/ifcopenshell-mcp](https://github.com/Daviidro/ifcopenshell-mcp)*

- **FreeCAD MCP**
  Model Context Protocol server connecting FreeCAD to Claude and Cursor for prompt-assisted 3D CAD modeling and scene manipulation.
  *GitHub: [bonninr/freecad_mcp](https://github.com/bonninr/freecad_mcp)*

- **Civil3D MCP**
  Model Context Protocol server for Autodesk Civil 3D with tools for creating, querying and editing points, alignments, profiles, surfaces and corridors.
  *GitHub: [Sacred-G/Civil3D-mcp](https://github.com/Sacred-G/Civil3D-mcp)*

- **Metashape MCP**
  Model Context Protocol server for Agisoft Metashape Professional 2.3+ that automates photogrammetry pipelines from image alignment and dense point clouds to DEM and orthomosaic export.
  *GitHub: [jenkinsm13/metashape-mcp](https://github.com/jenkinsm13/metashape-mcp)*

- **FEA-MCP**
  Model Context Protocol server for structural finite element analysis software, supporting geometry modeling, analysis execution and post-processing in ETABS and LUSAS.
  *GitHub: [GreatApo/FEA-MCP](https://github.com/GreatApo/FEA-MCP)*

- **idfkit-mcp**
  Model Context Protocol server for inspecting, editing and running EnergyPlus building energy simulation models with idfkit.
  *Website: [mcp.idfkit.com](https://mcp.idfkit.com/) · GitHub: [idfkit/idfkit-mcp](https://github.com/idfkit/idfkit-mcp)*

- **ifc-mcp**
  Local Model Context Protocol server for IFC and BIM workflows, running generated IfcOpenShell Python code in Pyodide alongside an integrated IFC viewer.
  *GitHub: [flinker-app/ifc-mcp](https://github.com/flinker-app/ifc-mcp)*

- **Notice Day Count**
  Open-source (MIT-0) AI agent skill and deterministic Python script that counts construction contract notice periods and flags knife-edge verdicts sensitive to a single rule.
  *GitHub: [truelinekits/notice-day-count](https://github.com/truelinekits/notice-day-count)*

- **AI Archi-Tec Studio**
  MIT-licensed Windows desktop app for the AI Archi-Tec architecture platform. Connects AI to live Rhino, Grasshopper, AutoCAD and Revit documents for inspection, supported edits and exports, including selected-plan transfers from AutoCAD to Rhino.
  *Website: [ai-arch.ir](https://ai-arch.ir/home) · GitHub: [MrHs6/ai-architec-studio](https://github.com/MrHs6/ai-architec-studio)*

- **CADground**
  Open-source 3D agent harness for real-world scans of buildings and infrastructure. Gives AI agents a virtual drone and tools to inspect scans, take measurements and reconstruct editable CAD geometry.
  *GitHub: [flatlogic/cadground](https://github.com/flatlogic/cadground)*

- **dynOllama**
  Local AI for Dynamo providing ZeroTouch nodes for Ollama language and vision models and ComfyUI workflows offline.
  *GitHub: [mdcnstrct/dynOllama](https://github.com/mdcnstrct/dynOllama)*

- **BIMTunnel MCP Suite**
  Windows suite connecting Revit, Navisworks, AutoCAD, Civil 3D, Structural Detailing (ASD), and SYNCHRO 4D Pro to AI via 1,043 MCP tools, Python/C# skills, and a 3D web viewer.
  *Website: [bimtunnel.github.io](https://bimtunnel.github.io/) · GitHub: [BIMTunnel/bimtunnel.github.io](https://github.com/BIMTunnel/bimtunnel.github.io)*

- **IfcMCP (IfcOpenShell)**
  Official IfcOpenShell MCP server and Python library (`ifcmcp`) wrapping `IfcQuery` and `IfcEdit` with an in-memory IFC model across tool calls so AI assistants can query and edit IFC files without intermediate file I/O.
  *Website: [docs.ifcopenshell.org](https://docs.ifcopenshell.org/ifcmcp.html) · GitHub: [IfcOpenShell/IfcOpenShell](https://github.com/IfcOpenShell/IfcOpenShell/tree/HEAD/src/ifcmcp)*

- **CalcBasis**
  Open-source engineering calculation engine and MCP server for AI agents, with 768+ calculations across threaded fasteners, welds, piping, pressure vessels and heat exchangers, structural steel, and loads, with unit checking, applicability checks and standards citations.
  *Website: [calcbasis.com](https://calcbasis.com) · GitHub: [CalcBasis/calcbasis](https://github.com/CalcBasis/calcbasis)*

- **AutoCAD MCP**
  Model Context Protocol server for AutoCAD providing over 240 tools to draw, edit, and read DWG and DXF drawings via live COM automation or headless `ezdxf`.
  *GitHub: [U-C4N/Autocad-MCP](https://github.com/U-C4N/Autocad-MCP)*

- **Tapir Archicad MCP**
  Model Context Protocol server exposing Archicad Tapir commands to AI assistants through autogenerated tools.
  *GitHub: [SzamosiMate/tapir-archicad-MCP](https://github.com/SzamosiMate/tapir-archicad-MCP)*

- **NavisCoord MCP**
  Open-source Model Context Protocol server for Autodesk Navisworks Manage 2024 to 2026 enabling AI-assisted model coordination queries.
  *GitHub: [HorizunGroup/naviscoord-mcp](https://github.com/HorizunGroup/naviscoord-mcp)*

- **Scan-to-BIM**
  Open-source codebase for automated Scan-to-BIM reconstruction via point cloud instance segmentation.
  *GitHub: [LTTM/Scan-to-BIM](https://github.com/LTTM/Scan-to-BIM)*

- **Aedifex**
  Open-source 3D architectural editor with an AI design assistant for building floor plans with walls, doors, windows, and spatial layouts.
  *GitHub: [TangSY/aedifex](https://github.com/TangSY/aedifex)*

- **Gridline**
  Portable AI agent skills, subagents, and plugins for architecture and AEC workflows across Claude Code, Codex, and Gemini CLI.
  *GitHub: [MakeItEzzz555/Gridline](https://github.com/MakeItEzzz555/Gridline)*

- **Blender, Bonsai, IfcOpenShell & Sverchok Claude Skills**
  Collection of 73 deterministic Claude AI skills for AEC Python development across Blender, Bonsai, IfcOpenShell, and Sverchok.
  *GitHub: [FreekHeijting/Blender-Bonsai-ifcOpenshell-Sverchok-Claude-Skill-Package](https://github.com/FreekHeijting/Blender-Bonsai-ifcOpenshell-Sverchok-Claude-Skill-Package)*

- **Speckle Claude Skills**
  Collection of 25 Claude AI skills covering the Speckle Data Platform, object model, GraphQL API, and Python and C# SDKs.
  *GitHub: [FreekHeijting/Speckle-Claude-Skill-Package](https://github.com/FreekHeijting/Speckle-Claude-Skill-Package)*

- **ThatOpen Claude Skills**
  Collection of 18 Claude Code skills for building web-based BIM applications with ThatOpen Engine 3.3.x.
  *GitHub: [FreekHeijting/ThatOpen-Claude-Skill-Package](https://github.com/FreekHeijting/ThatOpen-Claude-Skill-Package)*

- **ArchSight AIOS**
  Building-industry AI agent skills, workflows, and multi-agent toolkit for BIM, IFC, and RAG.
  *GitHub: [ArchSightLabs/archsight-aios](https://github.com/ArchSightLabs/archsight-aios)*

- **RoomSmith**
  Open-source AI interior design agent that turns room photos into scaled floor plans, wall elevations, and renders.
  *GitHub: [Rumeasiyan/roomsmith](https://github.com/Rumeasiyan/roomsmith)*

- **floorplan-to-3d**
  Pipeline that segments architectural floor plans with a ResNet-UNet model and extrudes the detected polygons into 3D geometry.
  *GitHub: [Yytsi/floorplan-to-3d](https://github.com/Yytsi/floorplan-to-3d)*

- **Construction AI Tools**
  A searchable directory of 376 AI tools for construction and engineering, organized by category and use case. It helps AECO practitioners discover tools for design, BIM, estimating, scheduling, and site work.
  *Website: [kkvlove.github.io](https://kkvlove.github.io/sitetoolguide/construction-ai/)*

- **AWARE**
  Open-source (Apache-2.0) local-first Rust CLI and agentic workflow framework that wraps AECO software APIs and desktop sidecars into composable plain-text `.app` and `.flo` workflows for terminal AI agents.
  *Website: [aware-aeco.com](https://aware-aeco.com/) · GitHub: [aware-aeco/aware](https://github.com/aware-aeco/aware)*

- **TensorNode MCP server**
  Read-only MCP server that analyses beams, calculates section properties and looks up structural design modules. Free to use without an account; the source is not published.
  *Website: [tensornodehq.com](https://tensornodehq.com/agents/)*

- **Awesome AECO Python & Docker Template**
  Production-ready Python 3.12+ GitHub template repository with pinned `uv.lock`, Astral multi-stage non-root Docker build, and optional extras for openBIM (`IfcOpenShell`), Primavera P6 (`PyP6Xer`), and MCP servers.
  *GitHub: [awesome-aeco/awesome-aeco-template](https://github.com/awesome-aeco/awesome-aeco-template)*

- **Cobbie**
  Multi-agent LLM system for code-based BIM information extraction from IFC models, featuring dynamic Python tool creation, MLflow-tracked evaluation and companion code for the IFC-Bench benchmark. Licensed CC BY 4.0.
  *GitHub: [sylvainHellin/cobbie](https://github.com/sylvainHellin/cobbie)*

- **Querying BIM Models with LLM Agents (ECPPM 2026)**
  Companion code for the ECPPM 2026 paper comparing how LLM agents extract information across four IFC data representations using a shared agent harness, BAML LLM-as-judge evaluation and statistical tests. Licensed MIT.
  *GitHub: [sylvainHellin/ecppm-2026-du-hellin-fuchs-borrmann](https://github.com/sylvainHellin/ecppm-2026-du-hellin-fuchs-borrmann)*

## Digital Twins

- **iTwin.js**
  Open-source library from Bentley for creating and visualizing infrastructure digital twins.
  *GitHub: [iTwin/itwinjs-core](https://github.com/iTwin/itwinjs-core)*

- **PlayCanvas**
  Open-source WebGL game engine for building interactive 3D visualizations and digital twins.
  *GitHub: [playcanvas/engine](https://github.com/playcanvas/engine)*

- **3DTilesRendererJS**
  Open-source OGC 3D Tiles renderer for Three.js, Babylon.js, and React Three Fiber, used for streaming large-scale 3D city models and infrastructure digital twins.
  *GitHub: [NASA-AMMOS/3DTilesRendererJS](https://github.com/NASA-AMMOS/3DTilesRendererJS)*

## GIS & Mapping

- **QGIS**
  Free, open-source GIS for viewing, editing, and analyzing geospatial data.
  *GitHub: [qgis/QGIS](https://github.com/qgis/QGIS)*

- **CesiumJS**
  JavaScript library for 3D globes and map visualization, capable of streaming BIM data in a geospatial context.
  *GitHub: [CesiumGS/cesium](https://github.com/CesiumGS/cesium)*

- **OpenLayers**
  High-performance JS library for interactive maps on the web.
  *GitHub: [openlayers/openlayers](https://github.com/openlayers/openlayers)*

- **BlenderGIS**
  Blender addon to make the bridge between Blender's 3D data and 2D geographic data.
  *GitHub: [domlysz/BlenderGIS](https://github.com/domlysz/BlenderGIS)*

- **Awesome GIS**
  A curated list of GIS, remote sensing, 3D scanning, and other geospatial related sources.
  *GitHub: [sshuair/awesome-gis](https://github.com/sshuair/awesome-gis)*

- **3D City Database**
  Free 3D geodatabase for storing and managing semantic 3D city models on a standard spatial relational database.
  *GitHub: [3dcitydb/3dcitydb](https://github.com/3dcitydb/3dcitydb)*

- **CityJSON**
  Specification and schemas for CityJSON, a JSON-based encoding of the CityGML data model for 3D city models.
  *GitHub: [cityjson/specs](https://github.com/cityjson/specs)*

- **val3dity**
  Validator for 3D primitives against the ISO 19107 standard, comparable to PostGIS ST_IsValid for 3D.
  *GitHub: [tudelft3d/val3dity](https://github.com/tudelft3d/val3dity)*

- **mago 3DTiler**
  Java tool that converts 3D formats such as OBJ, glTF, CityGML and IFC into OGC 3D Tiles for digital twin services.
  *GitHub: [Gaia3D/mago-3d-tiler](https://github.com/Gaia3D/mago-3d-tiler)*

- **GRASS GIS**
  GIS suite for geospatial data management, analysis, modeling and visualization.
  *GitHub: [OSGeo/grass](https://github.com/OSGeo/grass)*

- **GeoServer**
  Open-source server for sharing and editing geospatial data using OGC standards.
  *GitHub: [geoserver/geoserver](https://github.com/geoserver/geoserver)*

- **PostGIS**
  Spatial database extender for PostgreSQL.
  *GitHub: [postgis/postgis](https://github.com/postgis/postgis)*

- **GDAL**
  Translator library for raster and vector geospatial data formats.
  *GitHub: [OSGeo/gdal](https://github.com/OSGeo/gdal)*

- **GeoPandas**
  Python library for working with geospatial vector data, with geometry operations, spatial joins and mapping.
  *GitHub: [geopandas/geopandas](https://github.com/geopandas/geopandas)*

- **GeoLibre**
  Cloud-native GIS platform that runs in the browser, on desktop and mobile, and inside Jupyter notebooks.
  *GitHub: [opengeos/GeoLibre](https://github.com/opengeos/GeoLibre)*

- **CloudCompare**
  3D point cloud and mesh processing software used for comparing and analyzing laser-scan survey data.
  *GitHub: [CloudCompare/CloudCompare](https://github.com/CloudCompare/CloudCompare)*

- **PDAL**
  Library for translating and processing point cloud data.
  *GitHub: [PDAL/PDAL](https://github.com/PDAL/PDAL)*

- **Potree**
  WebGL viewer for rendering very large point clouds in the browser.
  *GitHub: [potree/potree](https://github.com/potree/potree)*

- **OpenDroneMap**
  Open-source toolkit for processing drone imagery into orthophotos, elevation models, point clouds and 3D models.
  *GitHub: [OpenDroneMap/ODM](https://github.com/OpenDroneMap/ODM)*

- **3dfier**
  Tool that turns 2D GIS datasets into 3D city models by lifting polygons to elevations taken from a point cloud.
  *GitHub: [tudelft3d/3dfier](https://github.com/tudelft3d/3dfier)*

- **osgEarth**
  C++ SDK for building geospatially accurate 3D maps and terrain rendering into applications.
  *GitHub: [pelicanmapping/osgearth](https://github.com/pelicanmapping/osgearth)*

- **TerriaJS**
  Library for building web-based 2D and 3D geospatial data explorers, used for national and state digital twin platforms.
  *GitHub: [TerriaJS/terriajs](https://github.com/TerriaJS/terriajs)*

- **OSMnx**
  Python package for downloading, modeling, analyzing and visualizing street networks and other geospatial features from OpenStreetMap.
  *GitHub: [gboeing/osmnx](https://github.com/gboeing/osmnx)*

- **UrbanSim**
  Platform for building statistical models of cities and regions to support urban and land-use planning.
  *GitHub: [UDST/urbansim](https://github.com/UDST/urbansim)*

- **Entwine**
  Data organization library for indexing very large point clouds so they can be streamed and visualized.
  *GitHub: [connormanning/entwine](https://github.com/connormanning/entwine)*

- **pgPointcloud**
  PostgreSQL extension for storing and querying LiDAR point cloud data.
  *GitHub: [pgpointcloud/pointcloud](https://github.com/pgpointcloud/pointcloud)*

- **Mini5Planner**
  Desktop app for macOS and Windows that plans single and double grid photogrammetry flights for DJI Fly drones and exports them as WPML KMZ missions, used for site, excavation and stockpile surveys. Free to use; an optional paid Pro license adds terrain following and battery splitting.
  *Website: [anleggtech.no](https://www.anleggtech.no/en/mini5planner)*

- **NextGIS Web**
  Open-source (GPL-3.0) web GIS server for managing geospatial data, publishing web maps and supporting QGIS-based collaborative workflows.
  *Website: [nextgis.com](https://nextgis.com/nextgis-web/) · GitHub: [nextgis/nextgisweb](https://github.com/nextgis/nextgisweb)*

- **City2Graph**
  Python library that transforms geospatial and urban relations into graphs for Graph Neural Networks and spatial network analysis.
  *GitHub: [c2g-dev/city2graph](https://github.com/c2g-dev/city2graph)*

- **DEM.Net**
  Open-source C# Digital Elevation Model library for generating 3D terrain meshes, elevation profiles, and intervisibility reports.
  *GitHub: [dem-net/DEM.Net](https://github.com/dem-net/DEM.Net)*

- **DroneDB**
  Open-source software for storing, indexing, and sharing drone photogrammetry, orthophotos, point clouds, and geospatial survey datasets.
  *GitHub: [DroneDB/DroneDB](https://github.com/DroneDB/DroneDB)*

- **LASzip**
  Lossless compression library and CLI for LiDAR `.las` and `.laz` point cloud files used across surveying and Scan-to-BIM pipelines.
  *GitHub: [LASzip/LASzip](https://github.com/LASzip/LASzip)*

- **prepair**
  TU Delft 3D Geoinformation tool for automatic repair of GIS polygons according to OGC Simple Features and ISO 19107 rules.
  *GitHub: [tudelft3d/prepair](https://github.com/tudelft3d/prepair)*

- **pprepair**
  TU Delft 3D Geoinformation tool for validation and automatic repair of planar partitions in 2D/3D city and cadastral models.
  *GitHub: [tudelft3d/pprepair](https://github.com/tudelft3d/pprepair)*

- **Whitebox Next Gen**
  Rust geospatial libraries and tools for terrain analysis, hydrology, LiDAR, raster and vector processing, with Python, R and QGIS front ends. Useful for site analysis, drainage and earthworks studies.
  *Website: [whiteboxgeo.com](https://whiteboxgeo.com/) · GitHub: [jblindsay/whitebox_next_gen](https://github.com/jblindsay/whitebox_next_gen)*

- **whitebox-wasm**
  WebAssembly build of the Whitebox Next Gen libraries for reading and analyzing raster, vector and LiDAR data in the browser or Node.js, plus a WASI command-line runner for the terrain and hydrology tools.
  *GitHub: [opengeos/whitebox-wasm](https://github.com/opengeos/whitebox-wasm)*

## Project Management & Scheduling

- **OpenProject**
  Collaborative project management tool with Gantt charts, Agile workflows, and BIM integration.
  *GitHub: [opf/openproject](https://github.com/opf/openproject)*

- **LibrePlan**
  Resource planning and scheduling software for construction projects.
  *GitHub: [LibrePlan/libreplan](https://github.com/LibrePlan/libreplan)*

- **SiteView360**
  Desktop app for macOS and Windows that turns a site walk filmed with a 360 camera or a phone, plus a GPX track, into a Street View-style tour on a map. Used for pre-construction condition records and progress documentation.
  *Website: [anleggtech.no](https://www.anleggtech.no/en/siteview360)*

- **Vynoriq XER Viewer**
  Free, open-source viewer for Primavera P6 .xer schedules that runs in the browser, with a Gantt chart, critical path and float, 11 DCMA-style schedule checks and a compare of two updates. Files are not uploaded.
  *Website: [vynoriq.com](https://vynoriq.com/tools/xer-viewer/) · GitHub: [vynoriq/free-tools](https://github.com/vynoriq/free-tools/tree/HEAD/suite/src/tools/xer-viewer)*

- **MPXJ**
  Open-source library (Java, Python, .NET, and Ruby) for reading and writing project schedules across Primavera P6 (.xer, .pmxml), Microsoft Project (.mpp, .mspdi), and Asta Powerproject, including CPM scheduling and cost roll-ups.
  *Website: [mpxj.org](https://www.mpxj.org/) · GitHub: [joniles/mpxj](https://github.com/joniles/mpxj)*

- **GanttProject**
  Cross-platform desktop project scheduling application with task hierarchies, dependencies, milestones, baselines, resource load charts, PERT diagrams, and Microsoft Project import/export.
  *Website: [ganttproject.biz](https://www.ganttproject.biz/) · GitHub: [bardsoftware/ganttproject](https://github.com/bardsoftware/ganttproject)*

- **BIMROCKET**
  Open-source web platform for BIM project management with IFC model viewing, editing, measurements, model comparison, and BCF issue storage.
  *Website: [bimrocket.org](https://bimrocket.org/) · GitHub: [bimrocket/bimrocket](https://github.com/bimrocket/bimrocket)*

- **PyP6Xer**
  Python library for parsing, analyzing, and manipulating Oracle Primavera P6 .xer schedule files, including WBS, activities, relationships, calendars, resources, and float checks.
  *GitHub: [HassanEmam/PyP6Xer](https://github.com/HassanEmam/PyP6Xer)*

- **xerparser**
  Lightweight Python library that parses Oracle Primavera P6 .xer exports into structured Python objects.
  *GitHub: [jjCode01/xerparser](https://github.com/jjCode01/xerparser)*

- **Open PDF Studio**
  Open-source Rust-backed PDF viewer and editor for construction drawings, featuring markups, calibrated scale measurements, revision comparison, and CAD import across desktop, mobile, and browser.
  *Website: [open-pdf-studio.open-aec.com](https://open-pdf-studio.open-aec.com/) · GitHub: [OpenAEC-Foundation/open-pdf-studio](https://github.com/OpenAEC-Foundation/open-pdf-studio)*

- **SafetIbase**
  Open-source system for identifying, managing, and communicating health and safety hazards across construction projects.
  *GitHub: [safetibase/safetibase](https://github.com/safetibase/safetibase)*

- **Planit**
  Browser-based project scheduling tool built around dependency-driven scheduling, recalculating tasks, calendars, and resources dynamically on a Gantt timeline.
  *Website: [zgm4z.github.io](https://zgm4z.github.io/planit/) · GitHub: [zgm4z/planit](https://github.com/zgm4z/planit)*

- **PyP6Xer MCP Server**
  Model Context Protocol server for analyzing Primavera P6 .xer schedules, exposing critical path, earned value, float, and schedule quality checks to AI agents.
  *GitHub: [paulieb89/pyp6xer-mcp](https://github.com/paulieb89/pyp6xer-mcp)*

- **MCP for Primavera P6**
  Local Model Context Protocol server connecting AI assistants to Oracle Primavera P6 Professional databases for critical path analysis, DCMA 14-point checks, and what-if scenarios.
  *Website: [mcp-for-primavera-p6.pages.dev](https://mcp-for-primavera-p6.pages.dev/) · GitHub: [nizarhamza/p6-mcp](https://github.com/nizarhamza/p6-mcp)*

- **Horizun Project MCP**
  Model Context Protocol server for Microsoft Project schedules that runs without Java or a Microsoft Project install, providing a CPM engine, DCMA 14-point assessments, and a 4D BIM bridge.
  *GitHub: [HorizunGroup/horizun-msproject-mcp](https://github.com/HorizunGroup/horizun-msproject-mcp)*

- **CPP Lens Viewer**
  Browser-based viewer for Oracle Primavera P6 .xer schedules covering WBS, activities, relationships, and working-day calendars.
  *Website: [criticalpathpartners.ca](https://criticalpathpartners.ca/viewer/) · GitHub: [danafitkowski/cpp-lens-viewer](https://github.com/danafitkowski/cpp-lens-viewer)*

- **SiteKeep**
  Self-hosted, ISO 19650-aligned Common Data Environment (CDE) for construction projects, managing documents, BIM models, BCF issues, and approval workflows.
  *Website: [sitekeep.org](https://www.sitekeep.org/) · GitHub: [sitekeephq/sitekeep](https://github.com/sitekeephq/sitekeep)*

- **p6xer-mcp-server**
  Local Model Context Protocol server for analyzing Primavera P6 .xer schedule files, covering critical path, earned value, resource utilization, the DCMA 14-point assessment, comparison of two schedule updates and update-integrity checks. It writes a report file only when asked.
  *GitHub: [awesome-aeco/p6xer-mcp-server](https://github.com/awesome-aeco/p6xer-mcp-server)*

- **Construction field templates**
  Free CC BY 4.0 templates and short guides for site work: daily reports, extra work notes, owner-architect-contractor and subcontractor coordination agendas, and toolbox talks. Published by the makers of the commercial construction.chat product.
  *Website: [construction.chat](https://construction.chat/resources) · GitHub: [Construction-Chat/construction-field-templates](https://github.com/Construction-Chat/construction-field-templates)*

- **Contrat.io**
  Commercial web app with a free 30-day trial for comment resolution sheets in engineering document review on EPC, infrastructure and AEC projects. Reviewers log comments per revision, authors reply with response codes, and an audit trail is kept across revisions.
  *Website: [contrat.io](https://contrat.io/)*

- **Bidbacker Bid Deadline Calculator**
  Free browser calculator for electrical subcontractors that counts the working days before a bid date, works back to when supplier quote requests must go out, and exports the dates to a calendar file without sign-up.
  *Website: [bidbacker.com](https://bidbacker.com/bid-deadline-calculator)*

- **SpecBookLog**
  Browser-local parser that turns a text-based CSI MasterFormat spec book PDF into a submittal log with page and paragraph read-back, and diffs two revisions of the same book. Exports Procore's official 21-column .xlsx, a 10-column Autodesk Build CSV prepared for import review, and a clean 8-column Excel CSV. Free tier previews any 1–2 divisions; the full export and the addendum diff are paid.
  *Website: [specbooklog.com](https://specbooklog.com)*

- **Prewalk**
  Browser-based 360° virtual tour tool that links 360° photos (from a 360° camera or phone) or 360° renders from any 3D software into a walkable tour, shared as one link that opens on phones, desktops and VR headsets, or embedded on a web page. Used for presenting unbuilt designs to clients and documenting spaces room by room. Free plan up to 30 scenes at 8K; paid plans add 16K, more scenes, custom branding and password-protected tours. It does not generate 3D models.
  *Website: [prewalk.co](https://prewalk.co/)*

- **SpecFlight P6 XER Checker**
  Free browser-based Primavera P6 `.xer` schedule checker that validates updates against Caltrans 8-1.02, TxDOT Item 8, and USACE UFGS 01 32 01.00 10 rules locally with no file uploads.
  *Website: [specflight.truelinekits.com](https://specflight.truelinekits.com/check/)*

- **ACP Pre-Fabrication Checklist**
  CC BY 4.0 documentation toolkit for carrying one aluminium composite panel project record through technical-submittal, pre-fabrication, finish-control, receiving, handover and first-panel review stages. Includes reusable Markdown and CSV records, a worked hypothetical example and automated link and interface checks.
  *GitHub: [jacobzrkl-dot/acp-pre-fabrication-checklist](https://github.com/jacobzrkl-dot/acp-pre-fabrication-checklist)*

- **msp-export**
  Pure-Python (MIT) parser for Microsoft Project binary `.mpp` and XML schedule files that exports tasks, resources, assignments, and dependencies to JSON without requiring Java or Microsoft Project.
  *GitHub: [andrewbergsma/msp-export](https://github.com/andrewbergsma/msp-export)*

- **Zea 4D Schedule Viewer**
  Open-source (MIT) web-based 4D BIM schedule visualization demo built on Zea Engine that links construction schedule activities to building model components over time.
  *GitHub: [ZeaInc/4d-schedule-viewer](https://github.com/ZeaInc/4d-schedule-viewer)*

- **xerlint**
  Zero-dependency Go CLI, GitHub Action, and MCP server for validating Primavera P6 `.xer` construction schedules offline with DCMA 14-point checks, schedule diffing, and PII redaction.
  *GitHub: [dnoe/xerlint](https://github.com/dnoe/xerlint)*

- **SAM Scheduler**
  Free, open-source project scheduling for construction, on Windows and macOS or in the browser. Covers the critical path, resources and costs, progress and delay analysis; opens and saves MPP, XER, MSPDI XML, MPX and Excel, and includes an MCP server for AI agents.
  *Website: [samandsain.com](https://samandsain.com/sam-schedule) · GitHub: [SamandSain/sam-scheduler](https://github.com/SamandSain/sam-scheduler)*

- **Equipment Availability Calculator**
  Free browser calculator that checks a construction equipment request against one booking and one maintenance hold over 14 days. It shows the first available dates and flags when the daily totals could hide a machine swap.
  *Website: [recruiting-workload-planner-rony.distractedhero.chatgpt.site](https://recruiting-workload-planner-rony.distractedhero.chatgpt.site/equipment-availability-calculator)*

- **Vynoriq Title Block Reader**
  Free, open-source tool that builds a drawing register (number, title and revision) from a folder of PDF drawings in the browser. Files are not uploaded.
  *Website: [vynoriq.com](https://vynoriq.com/tools/title-block-reader/) · GitHub: [vynoriq/free-tools](https://github.com/vynoriq/free-tools/tree/HEAD/suite/src/tools/title-block-reader)*

- **Vynoriq Transmittal Maker**
  Free, open-source document transmittal maker in the browser that builds a numbered transmittal PDF with signature boxes and keeps a running log that exports to Excel. Files are not uploaded.
  *Website: [vynoriq.com](https://vynoriq.com/tools/transmittal-maker/) · GitHub: [vynoriq/free-tools](https://github.com/vynoriq/free-tools/tree/HEAD/suite/src/tools/transmittal-maker)*

- **ScopeOps printable scope variation checklist**
  Free printable checklist from ScopeOps by Venward for recording proposed scope changes, documenting acceptance of the exact version, and reconciling billing separately. It gives construction project teams a blank checklist and a clearly fictional worked example of a variation that changes a delivery date without changing the fee.
  *Website: [scopeops.venward.io](https://scopeops.venward.io/scopeops/#scope-variation-checklist)*

- **P6 Import Check**
  Browser-based check that compares an activity update spreadsheet with a Primavera P6 export (XLSX, CSV or XER) taken after the import, and lists each status, date, percent and duration that P6 does not hold as sent. Files are read in the browser and are not uploaded.
  *Website: [p6check.atesensoftware.com](https://p6check.atesensoftware.com/)*

- **Form347**
  Fills the U.S. Department of Labor WH-347 weekly certified payroll form for Davis-Bacon construction contracts from a QuickBooks Online, Gusto, CSV or Excel payroll export. It checks overtime, wage determination rates, fringe credit and apprentices in the browser before writing the PDF.
  *Website: [wh347.atesensoftware.com](https://wh347.atesensoftware.com/)*

- **Kaneo**
  MIT-licensed project management platform with Kanban boards, backlogs, Gantt charts, time tracking, free custom OIDC SSO, REST API, and a built-in MCP endpoint.
  *Website: [kaneo.app](https://kaneo.app/) · GitHub: [usekaneo/kaneo](https://github.com/usekaneo/kaneo)*

- **Vikunja**
  Go and Vue task management platform supporting list, Kanban, table, and Gantt views with dependency arrows, CalDAV sync, free OIDC/LDAP authentication, and a built-in MCP server.
  *Website: [vikunja.io](https://vikunja.io/) · GitHub: [go-vikunja/vikunja](https://github.com/go-vikunja/vikunja)*

- **Leantime**
  Goals-focused project management system built on PHP and MySQL with Kanban boards, Gantt timelines, free timesheets, free OIDC/LDAP SSO, and a bundled MCP server plugin.
  *GitHub: [Leantime/leantime](https://github.com/Leantime/leantime)*

- **Plane**
  Open-core agile issue, cycle, and module tracker with list, board, spreadsheet, calendar, and Gantt views, native webhooks, and an official MCP server; SAML/OIDC SSO and time tracking require paid tiers.
  *Website: [plane.so](https://plane.so/) · GitHub: [makeplane/plane](https://github.com/makeplane/plane)*

- **WeKan**
  MIT-licensed Kanban board platform with swimlanes and native enterprise authentication including OIDC, LDAP, SAML, CAS, Kerberos, and passkeys.
  *Website: [wekan.fi](https://wekan.fi/) · GitHub: [wekan/wekan](https://github.com/wekan/wekan)*

- **Taiga**
  Open-source Scrum and Kanban project tracker featuring sprint backlogs, story points, burndown charts, epics, REST API, and JSON project export.
  *GitHub: [taigaio/taiga-back](https://github.com/taigaio/taiga-back)*

- **Redmine**
  Ruby on Rails issue tracking and project management platform with role-based access control, custom workflows, Gantt charts, built-in time tracking, and a REST API.
  *GitHub: [redmine/redmine](https://github.com/redmine/redmine)*

- **Kanboard**
  Minimalist MIT-licensed Kanban board backed by PHP and optional SQLite, featuring automation rules and a JSON-RPC API.
  *Website: [kanboard.org](https://kanboard.org/) · GitHub: [kanboard/kanboard](https://github.com/kanboard/kanboard)*

- **Schedule Viewer**
  Free browser viewer for Microsoft Project (.mpp, .xml) and Primavera P6 (.xer) schedules, with a Gantt chart, search and filters, and a compare of two versions. Files are read in the browser and not uploaded; an Excel and PDF export is paid.
  *Website: [schedules.bukharilabs.com](https://schedules.bukharilabs.com/)*

- **SteelFlow Weld Reports**
  Free browser tool that builds a weld log, visual (VT) and NDT reports, a repair list and a welder list from entered or pasted welds, and flags missing data, welder certificates not valid on the welding day and dates out of order before anyone signs. The data stays in the browser.
  *Website: [ultratechai.net](https://ultratechai.net/steelflow/weld-reports/)*

- **Construction site templates**
  Free CC BY 4.0 Excel templates for site work: daily report, variation order, handover and snag list, weekly crew timesheet by job, job cost tracker, and a solar panel and battery calculator for off-grid site cameras.
  *GitHub: [OndrejKnedla/construction-site-templates](https://github.com/OndrejKnedla/construction-site-templates)*

## Cost Estimation & Quantity Takeoff

- **BidWright**
  Open-source AI-native construction estimating: 2D/3D takeoff, assemblies, pricing, scheduling, and quotes.
  *GitHub: [braedonsaunders/bidwright](https://github.com/braedonsaunders/bidwright)*

- **Simulateur Prix Construction Maison**
  Free French-market construction cost estimator. Estimates building prices per m² based on 36 criteria and 25 budget categories (structural work, roofing, insulation, plumbing, etc.).
  *Website: [simulateur-prix-construction-maison.fr](https://simulateur-prix-construction-maison.fr/)*

- **Concrete Estimator Hub Calculators**
  Browser-based and WordPress-embeddable concrete planning calculators for slabs, bags, ready-mix comparison, and job worksheets.
  *Website: [concreteestimatorhub.com](https://concreteestimatorhub.com/)*

- **OpenConstructionERP**
  Self-hosted construction ERP with BOQ and cost databases, PDF/CAD/BIM quantity takeoff, estimating, and 4D/5D scheduling.
  *GitHub: [datadrivenconstruction/OpenConstructionERP](https://github.com/datadrivenconstruction/OpenConstructionERP)*

- **OpenTakeoff**
  Open-source PDF takeoff tool for measuring quantities off construction drawings, usable from a browser canvas or driven by AI agents through an MCP server.
  *GitHub: [Kentucky-ai/opentakeoff](https://github.com/Kentucky-ai/opentakeoff)*

- **debim**
  Declarative BIM engine and Building-as-Code compiler that calculates material quantities, generates cost estimates from price catalogs, compiles to IFC4, and produces standalone 3D HTML viewers.
  *Website: [prida-takon.github.io](https://prida-takon.github.io/debim/) · GitHub: [PRIDA-TAKON/debim](https://github.com/PRIDA-TAKON/debim)*

- **Concrete Mix AI**
  Free concrete quantity takeoff from PDF or DWG plans (concrete, rebar, and CMU), with each quantity traced to the drawing. No account required.
  *Website: [concretemixai.com](https://concretemixai.com/free-takeoff)*

- **Level Commercial Building Value & Trade Expenditure Calculator**
  Calculates annual commercial building maintenance and trade-service expenditure across 51 US states/DC, 11 commercial property types, and 7 trades using 9,084,887 commercial property records, CBECS/BOMA/IFMA benchmarks, and a read-only MCP server.
  *Website: [levelcfo.com](https://levelcfo.com/tools/building-revenue-calculator/) · GitHub: [levelcfo/trade-economy-index-data](https://github.com/levelcfo/trade-economy-index-data)*

- **EstimatorSuite**
  Free construction calculator library and estimating software reviews for US contractors. Covers concrete, roofing, HVAC, drywall, decking, fencing, and landscaping; the calculation engine is MIT-licensed.
  *Website: [estimatorsuite.com](https://estimatorsuite.com/) · GitHub: [estimatorsuite/construction-calculators](https://github.com/estimatorsuite/construction-calculators)*

- **Alsaba Cloud BOQ Pricing**
  Web tool that prices an uploaded bill of quantities (Excel or PDF) line by line for the Saudi market and returns a priced workbook; rates without a library price are marked as preliminary estimates. Arabic and English, with a free tier.
  *Website: [alsaba.cloud](https://alsaba.cloud/en/boq)*

- **Vynoriq PlanMark**
  Free, open-source PDF drawing markup in the browser: revision clouds, callouts and stamps, length, area and count take-off at the sheet scale, and revision compare. Files are not uploaded.
  *Website: [vynoriq.com](https://vynoriq.com/tools/planmark/) · GitHub: [vynoriq/free-tools](https://github.com/vynoriq/free-tools/tree/HEAD/redline)*

- **HVAC Sizing Tools**
  Free US screening calculators for heat pump and mini-split size, airflow, duct diameter, water heater first-hour rating and replacement cost ranges, each showing the formula with the entered values. Results are planning estimates, not a Manual J load calculation.
  *Website: [hvac-calculators.vercel.app](https://hvac-calculators.vercel.app/)*

- **DDC CWICR**
  Open multilingual construction cost database containing over 55,000 work items and 27,000 resources across 30 regions, structured for 5D BIM cost pipelines and semantic search.
  *GitHub: [datadrivenconstruction/OpenConstructionEstimate-DDC-CWICR](https://github.com/datadrivenconstruction/OpenConstructionEstimate-DDC-CWICR)*

- **GEstimator**
  Open-source desktop software for preparing quantity and cost estimates for civil and electrical works, including schedule-of-rates management and detailed rate analysis.
  *Website: [manuvarkey.github.io](https://manuvarkey.github.io/GEstimator/) · GitHub: [manuvarkey/GEstimator](https://github.com/manuvarkey/GEstimator)*

- **IngePresupuestos**
  Open-source civil engineering budgeting software featuring unit price analysis (ACU), critical-path Gantt charts, MS Project round-trip, and project cost control.
  *Website: [ingepresupuestos.com](https://ingepresupuestos.com/) · GitHub: [ingelibre/ingepresupuestos](https://github.com/ingelibre/ingepresupuestos)*

- **Open Calc Studio**
  Open-source construction cost estimating software for desktop and browser by the OpenAEC Foundation, supporting supplier price libraries, BC3 measurement lines, and formula evaluation.
  *Website: [open-calc-studio.open-aec.com](https://open-calc-studio.open-aec.com/) · GitHub: [OpenAEC-Foundation/open-calc-studio](https://github.com/OpenAEC-Foundation/open-calc-studio)*

- **TakeoffCraft**
  Open-source quantity takeoff and estimating tool for calibrated linear, area, and count measurements from PDF plans with assemblies and cost exports.
  *Website: [getcadcraft.com](https://getcadcraft.com/apps/takeoffcraft) · GitHub: [getcadcraft/takeoffcraft](https://github.com/getcadcraft/takeoffcraft)*

- **pdf2takeoff**
  Browser-based construction quantity takeoff for PDF drawings, scans, and DXF files with scale calibration, symbol auto-counting, Excel export, Bluebeam-compatible markups, and an MCP server. Files are not uploaded.
  *Website: [pdf2takeoff.com](https://pdf2takeoff.com/) · GitHub: [ajflow/pdf2takeoff](https://github.com/ajflow/pdf2takeoff)*

- **PyCostEstimates**
  pyRevit extension that automates quantity takeoff, material costing, and Bill of Quantities (BOQ) generation directly inside Autodesk Revit.
  *GitHub: [SwanaWJ/pyrevit-CostEstimates.extension](https://github.com/SwanaWJ/pyrevit-CostEstimates.extension)*

- **qto**
  Open-source CLI for IFC quantity takeoff with pluggable cost classification mappings including UniFormat, MasterFormat, NRM, and OmniClass.
  *GitHub: [aec-platform/qto](https://github.com/aec-platform/qto)*

- **Craft Quantities**
  Free browser-based construction quantity takeoffs with cited formulas, from whole-job bill of materials to quote checking; it publishes no prices. The linked repository holds only the underlying open data (CC BY 4.0).
  *Website: [craftquantities.com](https://craftquantities.com/) · GitHub: [Axelima/craftquantities-open-data](https://github.com/Axelima/craftquantities-open-data)*

- **MoreMoreTools Carpentry & Framing Calculators**
  Free browser-based carpentry layout and quantity takeoff calculators for IRC stair stringers, common rafters, drywall sheets and joint compound, hardwood board-foot volume, board-and-batten spacing, and wainscoting molding, backed by an MIT-licensed TypeScript layout engine.
  *Website: [moremoretools.com](https://moremoretools.com/stair-stringer-calculator/) · GitHub: [nextCY/carpentry-layout](https://github.com/nextCY/carpentry-layout)*

- **Bid Revision Check**
  Browser-based tool for construction estimators that compares required bid addenda with supplier quote logs by proposal and trade. It flags missing confirmations and quantity discrepancies and prepares individual follow-up drafts.
  *Website: [bid-revision-check.mkl.chatgpt.site](https://bid-revision-check.mkl.chatgpt.site/)*

- **Planispan**
  Measures lengths and areas with cutouts on PDF plans, counts symbols, compares revisions and exports quantity takeoffs to spreadsheets.
  *Website: [planispan.github.io](https://planispan.github.io/planispan/) · GitHub: [planispan/planispan](https://github.com/planispan/planispan)*

- **au-construction-ai-estimator**
  MIT-licensed CLI, ES module, and browser tool for Australian construction tender estimating, covering 10% GST and retention calculations, supplier price-drift checks, and ATO Modulus-89 ABN validation.
  *Website: [theaiconsultancy.com.au](https://theaiconsultancy.com.au/construction-trades-ai-quoting-benchmark-australia/) · GitHub: [jeremy665/au-construction-ai-estimator](https://github.com/jeremy665/au-construction-ai-estimator)*

- **Zumen (Drawing Measure)**
  Measure lengths, floor areas and wall areas at real scale from PDF or image drawings by entering one known dimension, with a loupe, Apple Pencil support and paper-drawing scanning, and without sending drawings off the device. The web version is free with no sign-up or uploads, the iOS/iPadOS/macOS app is free with a one-time Pro purchase, and the Windows version is a paid one-time purchase.
  *Website: [d1v1b.com](https://d1v1b.com/en/zumen)*

- **Bidbacker Voltage Drop Calculator**
  Browser calculator for electricians and electrical estimators that checks voltage drop on a branch or feeder run. It uses NEC Chapter 9 Table 8 resistance for copper and aluminum, suggests the smallest wire size under the target percentage, and shows each step without sign-up or email.
  *Website: [bidbacker.com](https://bidbacker.com/voltage-drop-calculator)*

- **Bidbacker Conduit Fill Calculator**
  Browser calculator that checks conduit fill for mixed conductor sizes and insulation types such as THHN and XHHW. It applies the NEC Chapter 9 percentage limits and picks the smallest conduit trade size that passes. The table values behind each result stay visible for review. Works without sign-up or email, useful when estimators price raceway during takeoff.
  *Website: [bidbacker.com](https://bidbacker.com/conduit-fill-calculator)*

- **Dooza Free PDF Takeoff Tool**
  Free client-side browser PDF quantity takeoff tool for calibrating blueprint scales and measuring area, linear runs, and point counts with CSV export. Runs locally in the browser with no account required (supports imperial US and metric AU/international plans).
  *Website: [dooza.ai](https://www.dooza.ai/free-takeoff-tool)*

- **Construction Calculator Online**
  A free collection of browser-based construction calculators for estimating concrete volume, room area, and perimeter from project measurements.
  *Website: [constructioncalculatoronline.com](https://constructioncalculatoronline.com/)*

- **CivilCalc India**
  Offline browser tool for estimating material quantities and preparing bar bending schedules from site measurements. Exports bills of quantities with editable Indian rupee rates to Excel.
  *Website: [homeauraconstruction.github.io](https://homeauraconstruction.github.io/civilcalc-india/) · GitHub: [homeauraconstruction/civilcalc-india](https://github.com/homeauraconstruction/civilcalc-india)*

- **Bidbacker Electrical Bid Calculator**
  Browser calculator for electrical contractors and estimators that turns a takeoff into a bid price from labor hours, rate, material, equipment, overhead and profit, showing markup and margin side by side without sign-up or email.
  *Website: [bidbacker.com](https://bidbacker.com/electrical-bid-calculator)*

- **BuildRoost Roof Area & Material Calculator**
  Free browser calculator that converts a horizontal footprint and roof pitch into sloped area, or accepts an already measured roof area, and applies waste allowance and package coverage to estimate roofing squares and whole packages without an account.
  *Website: [buildroost.com](https://buildroost.com/tools#roof-material-calculator)*

- **SteelFlow IFC to Excel**
  Free browser tool that reads an IFC steel model and exports a list of steel parts to Excel, grouped by profile, grade and length. Weights missing from the file are calculated from the part volume, and the model is not uploaded.
  *Website: [ultratechai.net](https://ultratechai.net/steelflow/ifc-to-excel/)*

- **Pour Sheet Batch**
  Pour Sheet Batch calculates concrete volumes and material costs for multiple driveways from CSV, JSON or formatted notes. Estimators can specify separate thicknesses for the slab and flared apron, flag incomplete rows for follow-up and print an estimate for each job.
  *Website: [pour-sheet.s4791239.chatgpt.site](https://pour-sheet.s4791239.chatgpt.site/batch/)*

- **Houtvergelijker**
  Timber price comparison and cutting plan tool for the Netherlands and Belgium. Compares daily prices from more than 220 timber merchants and calculates metric cutting plans and timber lists for beams, battens and sheet material; there is a free tier, and full job costing is a paid plan.
  *Website: [houtvergelijker.nl](https://houtvergelijker.nl/en/)*

- **PreConstruct AI**
  Takeoff and estimating from PDF drawing sets for drywall, concrete and wood framing subcontractors, with the sheet and the arithmetic shown beside each quantity read from the drawings. Paid software; the calculators on the site are free.
  *Website: [preconstructai.com](https://preconstructai.com/)*

- **Atesen Tool Sets for Bluebeam Revu**
  Paid Tool Chest files (.btx) for electrical, mechanical/HVAC, and fire protection plus plumbing takeoff in Bluebeam Revu 20 and 21. The count, length and area tools carry a trade, system, CSI cost code and waste allowance, so the Markups list summary groups quantities by trade.
  *Website: [atesensoftware.com](https://atesensoftware.com/bluebeam-tool-sets/)*

- **Drawform**
  Browser-based and MCP-accessible progress billing checker for US construction Schedules of Values and AIA-style G702/G703 pay applications. Audits overbilling, retainage, stored-material headroom, and draw roll-forwards in integer cents with printable and CSV exports (independent tool, not affiliated with AIA).
  *Website: [usedrawform.com](https://usedrawform.com/)*

- **FramingBlueprint**
  Free browser-local carpentry and deck framing calculators for stair stringers, roof rafters, deck joists, deck beams, and board feet, with 1/16-inch framing-square SVG blueprints and IRC R311.7 and AWC DCA-6 presets.
  *Website: [framingblueprint.com](https://framingblueprint.com/)*

- **Steel Weight Calculator**
  Free browser calculator for structural steel weights: IPE, HEA, HEB and UPN sections by length and quantity, plus plates and flat bars, with a running list, total tonnage and CSV export. Uses nominal EN section values and is MIT licensed.
  *Website: [ultratechai.github.io](https://ultratechai.github.io/steel-weight-calculator/) · GitHub: [ultratechai/steel-weight-calculator](https://github.com/ultratechai/steel-weight-calculator)*

- **BuildQuivo**
  Free web calculators for construction and garden quantities (51 calculators and 41 guides) with metric and US units, no signup, and visible formulas with worked examples.
  *Website: [buildquivo.com](https://buildquivo.com/)*

- **RoofEstimateCalc**
  Browser-local US roofing geometry, pitch, shingle bundle, metal panel, tile, rafter/truss, ASCE 7-22 roof load, and SMACNA gutter sizing calculators with live 2D SVG diagrams, contractor Bill of Materials (BOM) outputs, and client-side PDF-1.4 estimate exports. All 20 calculators run free without signup or server uploads.
  *Website: [roofestimatecalc.com](https://roofestimatecalc.com/)*

- **APD paint coverage calculator**
  Free browser-based paint quantity estimator for renovation and maintenance projects, using measured surface area, excluded openings, coats, product coverage in square metres per litre and a waste allowance to calculate litres. The tool runs locally in the browser with documented assumptions.
  *Website: [advanced-painting-and-decorating-ptyltd.github.io](https://advanced-painting-and-decorating-ptyltd.github.io/paint-coverage-calculator/calculator.html) · GitHub: [Advanced-Painting-And-Decorating-PtyLtd/paint-coverage-calculator](https://github.com/Advanced-Painting-And-Decorating-PtyLtd/paint-coverage-calculator)*

- **Strukt**
  Compares amounts awarded for 22 types of public works in France since 2024. The French-language site provides sample sizes, median amounts and quartiles excluding VAT, with CSV downloads.
  *Website: [struktpro.fr](https://struktpro.fr/prix-travaux-publics)*

- **InvoiceVan**
  Residential contractors can turn a site message into a line-item estimate using their own rates, then carry the work through to a PDF invoice and payment receipt.
  *Website: [invoicevan.com](https://invoicevan.com)*

- **HomeCostCalcPro**
  Free website with 24 calculators for estimating home building, renovation, and repair costs.
  *Website: [homecostcalcpro.com](https://homecostcalcpro.com)*

- **Concrete Quantity**
  77 free concrete calculators for quantity takeoff and materials estimation for slabs, footings, walls, columns and stairs, with formulas, worked examples and imperial and metric units; no signup.
  *Website: [concretequantity.com](https://concretequantity.com)*

- **Bath Budget Lab**
  Calculates shower wall and floor tile quantities from dimensions, openings, waste allowance and carton coverage. Compares measured area with the area billed in two installation quotes.
  *Website: [bathbudgetlab.com](https://bathbudgetlab.com/cost-to-tile-a-shower/)*

- **Order Split Supplier Price Check**
  Free browser calculator for estimators comparing material quotes by unit price and whole boxes before freight. For 1,500 flooring screws starting with no stock, switching from $25 per 500 to $19 per 400 cuts the unit price by 5% but raises the bill from $75 to $76, leaving 100 screws over.
  *Website: [order-split.prodbysilky.chatgpt.site](https://order-split.prodbysilky.chatgpt.site/price-check/)*

- **PayAppCheck**
  Makes and checks AIA-style G702/G703 construction pay applications in the browser: subcontractors can fill out and download PDF or Excel forms without an account, while general contractors and owners can upload a PDF, scan, or Excel file to recalculate every line and flag discrepancies. Free to make, download, and send, with paid extras; not affiliated with the AIA.
  *Website: [payappcheck.com](https://payappcheck.com/)*

- **Drywall Calculator**
  Free browser estimator for drywall quantity takeoff: from room dimensions, wall height and door/window openings it calculates sheets by size, joint compound, tape, screws, corner bead, primer, paint, framing, board weight and total cost, with waste, finish level, labor and tax inputs.
  *Website: [drywallcalculator.site](https://drywallcalculator.site)*

- **Concrete Calculator**
  Free browser calculator for concrete quantity takeoff and cost estimation for slabs, footings, walls, columns, stairs and curbs. It reports volume in cubic yards, m³, CFT and Brass with waste allowance, pre-mix bag counts, nominal M10–M25 mix materials and ready-mix vs bagged cost, with no signup.
  *Website: [concretecalculatorr.store](https://concretecalculatorr.store/)*

- **My Building Calculators**
  Free residential construction calculators for joist and header spans, concrete, stairs, roofing and materials. Span results name the IRC table used.
  *Website: [mybuildingcalculators.com](https://mybuildingcalculators.com/)*

- **BidTrellis field kit**
  Free Excel workbook and fillable PDF checklist for comparing two revisions of a subcontractor quote. Estimators can record scope exclusions, price missing work and distinguish unpriced items from zero allowances before handoff.
  *Website: [bidtrellis.skippingpenny32.chatgpt.site](https://bidtrellis.skippingpenny32.chatgpt.site/) · GitHub: [Amazon-Dev12345/bidtrellis-field-kit](https://github.com/Amazon-Dev12345/bidtrellis-field-kit)*

## Open-Source ERP & Business Operations

- **ERPNext**
  Full-suite GPL-3.0 ERP built on the MIT-licensed Frappe Framework, unifying general ledger accounting, procurement, MRP, HR, timesheets, project billing, auto-generated REST APIs, and regional e-invoicing compliance.
  *GitHub: [frappe/erpnext](https://github.com/frappe/erpnext)*

- **Aureus ERP**
  MIT-licensed modular ERP built on Laravel and FilamentPHP covering accounting, purchasing, inventory, manufacturing, HR, CRM, and RBAC with zero per-seat fees.
  *GitHub: [aureuserp/aureuserp](https://github.com/aureuserp/aureuserp)*

- **Dolibarr**
  Lightweight PHP and SQL ERP/CRM suite with opt-in modules for double-entry accounting, proposals, contracts, stock, projects, a built-in Module Builder, and an OpenAPI REST interface.
  *Website: [dolibarr.org](https://www.dolibarr.org/) · GitHub: [Dolibarr/dolibarr](https://github.com/Dolibarr/dolibarr)*

- **Tryton**
  Modular Python and PostgreSQL ERP featuring strict double-entry and analytic accounting, built-in data historization, project time-and-materials billing, and five-year LTS releases with automated migrations.
  *GitHub: [tryton/tryton](https://github.com/tryton/tryton)*

- **iDempiere**
  Community-driven Java and PostgreSQL enterprise ERP built on a hot-pluggable OSGi architecture with native multi-tenancy, costing, supply chain, and built-in OIDC SSO and MFA.
  *Website: [idempiere.org](https://idempiere.org/) · GitHub: [idempiere/idempiere](https://github.com/idempiere/idempiere)*

- **Apache OFBiz**
  Apache-2.0 enterprise Java ERP framework providing an Entity Engine, Service Engine, general ledger, fixed assets, warehousing, MRP, and REST/SOAP APIs for bespoke system builds.
  *Website: [ofbiz.apache.org](https://ofbiz.apache.org/) · GitHub: [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework)*

- **Krayin CRM**
  MIT-licensed CRM built on Laravel and Vue.js for managing leads, contacts, quotes, sales pipelines, custom attributes, and email parsing.
  *GitHub: [krayin/laravel-crm](https://github.com/krayin/laravel-crm)*

- **InvenTree**
  Open-source Python and Django inventory, parts, and stock management system with BOM tracking, REST API, and an official Model Context Protocol plugin.
  *Website: [inventree.org](https://inventree.org/) · GitHub: [inventree/InvenTree](https://github.com/inventree/InvenTree)*

## Sample Models & Datasets

- **buildingSMART Certification Datasets**
  Simple building and infrastructure scenes provided in IFC2x3, IFC4 and IFC4.3 ADD2, used for education, implementation and software certification. Licensed CC BY 4.0.
  *GitHub: [buildingSMART/Certification-datasets](https://github.com/buildingSMART/Certification-datasets)*

- **Community Sample Test Files**
  Community-contributed IFC, BCF and IDS examples, including the Duplex Apartment, Medical-Dental Clinic and an IFC4.3 Chesapeake Bay Bridge-Tunnel model. Licensed CC BY 4.0 except where a dataset README states other terms.
  *GitHub: [buildingsmart-community/Community-Sample-Test-Files](https://github.com/buildingsmart-community/Community-Sample-Test-Files)*

- **KIT IFC Examples**
  IFC4 example buildings from the Karlsruhe Institute of Technology, including AC20-FZK-Haus and AC20-Institute-Var-2, plus bridge and road test files. Released for unrestricted use with credit to IAI/KIT.
  *Website: [ifcwiki.org](https://www.ifcwiki.org/index.php?title=KIT_IFC_Examples)*

- **IFC Gherkin Rules**
  Normative rules of the buildingSMART IFC Validation Service, with over 800 pass and fail IFC test files organised by rule.
  *GitHub: [buildingSMART/ifc-gherkin-rules](https://github.com/buildingSMART/ifc-gherkin-rules)*

- **IDS Audit Tool**
  Command-line tool and library that checks IDS files for schema and semantic errors, with sets of valid and invalid IDS test files.
  *GitHub: [buildingSMART/IDS-Audit-tool](https://github.com/buildingSMART/IDS-Audit-tool)*

- **3DBAG**
  Open 3D building model of the Netherlands at LoD1.2 to LoD2.2, delivered as tiled CityJSON, GeoPackage, OBJ, 3D Tiles and experimental IFC 4.3. Licensed CC BY 4.0.
  *Website: [3dbag.nl](https://3dbag.nl/) · GitHub: [3DBAG/3dbag-pipeline](https://github.com/3DBAG/3dbag-pipeline)*

- **Helsinki 3D City Models**
  City information model of Helsinki in CityGML and reality-mesh formats, downloadable by map sheet or WFS. Licensed CC BY 4.0.
  *Website: [avoindata.suomi.fi](https://avoindata.suomi.fi/data/en_GB/dataset/helsingin-3d-kaupunkimalli)*

- **GNI BIM Dataset**
  224 anonymised IFC building models from Technical University of Munich student projects, for BIM research and machine learning. Licensed CC BY 4.0.
  *Website: [zenodo.org](https://zenodo.org/records/19722012) · GitHub: [ZijianWang-ZW/GNI-BIM-Dataset](https://github.com/ZijianWang-ZW/GNI-BIM-Dataset)*

- **IFC-Bench**
  Benchmark of 1,026 questions over 31 IFC models, from a pool of 50, for evaluating LLM-based information extraction from BIM. Questions are licensed CC BY 4.0; each model keeps its own licence, including four under GPL-3.0.
  *Website: [huggingface.co](https://huggingface.co/datasets/ifc-bench/ifc-bench)*

- **BIM-Edit**
  Benchmark of 324 natural-language editing tasks on IFC models, scored on geometric, semantic and topological criteria. Licensed CC BY 4.0.
  *Website: [huggingface.co](https://huggingface.co/datasets/BIM-Edit/BIM-Edit)*

- **IfcEditBench**
  1,990 IFC editing tasks on 13 real projects, each checked by validity, intent, dependency and preservation checkers. Licensed CC BY 4.0.
  *Website: [huggingface.co](https://huggingface.co/datasets/wbw520wbw520/ifceditbench)*

- **BIMCompNet**
  Multimodal dataset of building components from real BIM models across 87 IFC classes, in mesh, image, point cloud, voxel and graph form. Code and the balanced subset are MIT licensed.
  *GitHub: [Yang-Mingsong/BIMCompNet](https://github.com/Yang-Mingsong/BIMCompNet)*

- **SAGC-A68**
  Space access graphs from 68 apartment building models for graph-based classification of space functions and elements. Licensed CC BY 4.0.
  *Website: [zenodo.org](https://zenodo.org/records/7805872) · GitHub: [A2Amir/SAGC-A68](https://github.com/A2Amir/SAGC-A68)*

- **LivingBIM**
  As-designed BIM, as-built point clouds and panoramas of an academic building for scan-to-BIM research. Licensed CC BY 4.0.
  *Website: [zenodo.org](https://zenodo.org/records/17934615)*

- **Swiss Dwellings**
  Floor-plan geometry and simulation results for about 45,000 apartments in 3,100 Swiss buildings. Licensed CC BY 4.0.
  *Website: [zenodo.org](https://zenodo.org/records/7788422)*

- **Construction Schedule Dataset (Cambridge)**
  About 300 anonymised schedules of construction projects, with start and finish times and how, where and when each project is built, supplied as one zipped JSON file for schedule risk research. Licensed CC BY 4.0.
  *Website: [repository.cam.ac.uk](https://www.repository.cam.ac.uk/handle/1810/307046)*

- **Mint Free 3D Models**
  Open catalog of 8,500+ static textured GLB 3D models (furniture, interiors, props across 38 categories) downloadable without signup, plus a public JSON catalog feed. Licensed CC0 1.0.
  *Website: [mint.gg/free-3d-models](https://mint.gg/free-3d-models) · GitHub: [mintdotgg/free-3d-models](https://github.com/mintdotgg/free-3d-models)*

- **ThePriceChart BLS PPI & State DOT Crosswalk**
  Open dataset mapping U.S. State DOT price-adjustment specifications to official BLS Producer Price Index series, with CSV/XLSX tables and preliminary-vs-final revision vintages (Zenodo DOI 10.5281/zenodo.24755641). Licensed CC0 1.0.
  *Website: [thepricechart.com/crosswalk](https://thepricechart.com/crosswalk/) · GitHub: [thepricechart/us-construction-bls-ppi-revision-benchmark](https://github.com/thepricechart/us-construction-bls-ppi-revision-benchmark)*

- **Workgrade Construction v1**
  Eighteen synthetic estimating cases in JSON test how AI handles conflicting specifications, missing bid items and change orders that require written approval. Licensed CC BY 4.0.
  *Website: [workgrade.org](https://workgrade.org/datasets/business-tasks/) · GitHub: [WorkgradeAI/workgrade-benchmarks](https://github.com/WorkgradeAI/workgrade-benchmarks)*

- **Structural Model Checks**
  Twelve small beam, frame, truss and column problems with exact answers (23 values in CSV), for verifying a SAP2000, ETABS or OpenSees setup before modelling a building, with a Python 2D frame solver and notes on common mismatches. Licensed MIT.
  *GitHub: [sharifpr-ir/structural-model-checks](https://github.com/sharifpr-ir/structural-model-checks)*

- **NVIDIA SimReady Assets**
  Open-source dataset of simulation-ready OpenUSD (`simready_usd`) 3D assets with physics and packaging metadata, covering building systems, appliances, equipment, and props for digital twins, rendering, and robotics simulation. Licensed CC BY 4.0.
  *Website: [huggingface.co](https://huggingface.co/datasets/nvidia/simready-assets)*

- **Zero-To-CAD 1M**
  One million synthetic, executable parametric CAD construction sequences from Autodesk AI Lab for text-to-3D and image-to-3D CAD generation. Licensed Apache 2.0.
  *Website: [huggingface.co](https://huggingface.co/datasets/ADSKAILab/Zero-To-CAD-1m)*

- **FloorPlanCAD**
  Architectural CAD floor plan dataset of 5,308 samples packaged in FiftyOne format for symbol spotting and object detection on drawings. Licensed CC BY-SA 4.0.
  *Website: [huggingface.co](https://huggingface.co/datasets/Voxel51/FloorPlanCAD)*

- **sand3d-cad**
  Dataset of 24,495 3D objects written as short Python programs paired with their generated OpenUSD files for code-driven 3D and CAD modeling. Licensed CC BY 4.0.
  *Website: [huggingface.co](https://huggingface.co/datasets/Sandflow/sand3d-cad)*

- **Parametric CAD Generation Dataset (FreeCAD)**
  Dataset of parametric CAD parts built for FreeCAD generation and benchmarking, pairing part identifiers with per-row CAD assets. Licensed Apache 2.0.
  *Website: [huggingface.co](https://huggingface.co/datasets/gnucleus-ai/cad-gen-freecad)*

- **Drone Building Scans**
  Drone photogrammetry test datasets for two commercial buildings in the Minneapolis suburbs, including full image sets with GPS, solved camera poses, and finished 3D models. Licensed CC BY 4.0.
  *Website: [huggingface.co](https://huggingface.co/datasets/Matt1up/drone-building-scans)*

- **Lithuania 0.5 m Compact LiDAR Tiles (TLI1)**
  Nationwide 0.5 m resolution LiDAR elevation and relief tiles derived from official Lithuanian open geospatial data (`Lidar_DR_LT` 2025). Licensed CC BY 4.0.
  *Website: [huggingface.co](https://huggingface.co/datasets/JonassSp/tenai-lithuania-lidar)*

- **World buildings**
  Global 3D building dataset covering every building with a known height and its published source attributes, rebuilt from Overture Maps releases. Licensed ODbL 1.0.
  *Website: [huggingface.co](https://huggingface.co/datasets/milleleaf/world-buildings)*

- **Floorplan Image Dataset**
  Curated dataset of architectural floorplan images for visual retrieval and computer-vision research. Licensed MIT.
  *Website: [huggingface.co](https://huggingface.co/datasets/JoaoMigSilva/floorplans)*

- **Construction Safety Dataset (Roboflow 100)**
  Real-world construction site object detection dataset for PPE and site safety vision models, formatted for YOLO training and evaluation. Licensed CC BY 4.0.
  *Website: [huggingface.co](https://huggingface.co/datasets/LibreYOLO/construction-safety-gsnvb)*

- **Horrd 3D Model Dataset**
  Architectural visualisers can filter GLB models of furniture, lighting and building entrances by dimensions in millimetres, triangle count and file size. The CSV and JSON tables and the models are licensed CC0 1.0.
  *Website: [horrd.com](https://horrd.com/models/data/)*

- **RWTH E3D DigitalHub Models**
  Coordinated architecture and MEP IFC models of a real building, including space-boundary-enriched and CFD variants from RWTH Aachen's Institute of Energy Efficiency and Sustainable Building. Licensed MIT.
  *GitHub: [RWTH-E3D/DigitalHub](https://github.com/RWTH-E3D/DigitalHub)*

- **BIMWise Models**
  Fictional school gymnasium reference models across four project phases, containing 14 IFC4 and 13 Revit files for architecture and structure. Licensed CC BY 4.0.
  *GitHub: [buildwise-be/BIMWise-Models](https://github.com/buildwise-be/BIMWise-Models)*

- **IFC Infrastructure Unit Tests**
  buildingSMART InfraRoom IFC infrastructure example files covering alignment, terrain, earthworks and drainage. Licensed CC BY 4.0.
  *GitHub: [bSI-InfraRoom/IFC-infra-unit-test](https://github.com/bSI-InfraRoom/IFC-infra-unit-test)*

- **Information Model Assurance (DfE)**
  837 Information Delivery Specification (IDS) rules published by the UK Department for Education to check IFC models of school buildings. Licensed CC BY 4.0.
  *GitHub: [DFE-EducationEstates/InformationModelAssurance](https://github.com/DFE-EducationEstates/InformationModelAssurance)*

- **BIM4LCA BIM Files**
  Housing and office building models, each in timber and concrete variants, provided as IFC and native authoring files for life-cycle assessment research. Licensed CC BY-SA 4.0.
  *Website: [nordicsustainableconstruction.com](https://www.nordicsustainableconstruction.com/knowledge/2024/august/bim4lca-files)*

- **Open Smart Home Data**
  Apartment model provided as IFC, Revit and linked data, paired with three months of room sensor readings. Licensed CC BY-SA 4.0.
  *GitHub: [TechnicalBuildingSystems/OpenSmartHomeData](https://github.com/TechnicalBuildingSystems/OpenSmartHomeData)*

- **TU Wien Escape Route IFC Test Models**
  Two IFC test buildings—one fictional and one real—prepared for automated escape-route and egress checking. Licensed CC BY 4.0.
  *Website: [researchdata.tuwien.ac.at](https://researchdata.tuwien.ac.at/records/a185k-86v39)*

- **AEC-Bench**
  Multimodal benchmark of 196 evaluation tasks for AI agents operating on real construction drawings, specifications and submittals. Licensed Apache 2.0.
  *GitHub: [nomic-ai/aec-bench](https://github.com/nomic-ai/aec-bench)*

- **BIBIMBAP**
  Benchmark of 100 text-to-BIM tasks covering create, read, update and delete operations with IFC models and automated test scripts. Licensed CC BY-SA 4.0.
  *Website: [nbharathik.github.io](https://nbharathik.github.io/bibimbap/)*

- **CodeIFC**
  Dataset of 27,142 IFC questions paired with Python query code, including 8,761 questions on 35 public IFC-Bench models. Licensed CC BY 4.0.
  *Website: [huggingface.co](https://huggingface.co/datasets/HFH0316/CodeIFC)*

- **Ishigaki-IDS-Bench**
  166 English and Japanese BIM requirements paired with reference IDS files for evaluating automated requirement-to-IDS generation. Licensed CC BY 4.0.
  *Website: [huggingface.co](https://huggingface.co/datasets/ONESTRUCTION/Ishigaki-IDS-Bench)*

- **Rohbau3D**
  504 laser scans from 14 construction sites totalling 12.5 billion points annotated across 17 building-element classes. Licensed MIT.
  *GitHub: [RauchLukas/Rohbau3D](https://github.com/RauchLukas/Rohbau3D)*

- **ResPlan**
  17,000 South Asian residential floorplans provided as vector geometry with room connectivity graphs. Data licensed CC BY 4.0; code licensed MIT.
  *GitHub: [m-agour/ResPlan](https://github.com/m-agour/ResPlan)*

- **Modified Swiss Dwellings (MSD)**
  More than 5,300 floorplans of Swiss building complexes enriched with space access graphs for layout generation and analysis. Licensed CC BY 4.0 / CC BY-SA 4.0.
  *Website: [caspervanengelenburg.github.io](https://caspervanengelenburg.github.io/msd-eccv24-page/)*

- **Project PLATEAU**
  Open CityGML 3D city models covering more than 300 Japanese cities with building use and construction-age attributes. Licensed PDL 1.0 (CC BY compatible).
  *Website: [mlit.go.jp](https://www.mlit.go.jp/plateau/en/)*

- **EUBUCCO**
  European building-stock database covering more than 322 million buildings with footprint, height, floors, use and construction year. Licensed ODbL.
  *Website: [eubucco.com](https://eubucco.com/)*

- **Overture Maps Buildings**
  Global dataset of roughly 2.5 billion building footprints merged from OpenStreetMap and other open sources. Licensed ODbL.
  *Website: [docs.overturemaps.org](https://docs.overturemaps.org/guides/buildings/)*

- **BDNB (Base de Données Nationale des Bâtiments)**
  French national building database covering 32 million buildings with construction year, use, height, materials and energy ratings. Licensed Licence Ouverte 2.0.
  *Website: [data.gouv.fr](https://www.data.gouv.fr/datasets/base-de-donnees-nationale-des-batiments)*

- **Building Data Genome Project 2**
  Hourly time-series measurements from 3,053 energy meters across 1,636 non-residential buildings for benchmarking and forecasting. Licensed CC BY-SA 4.0.
  *GitHub: [buds-lab/building-data-genome-project-2](https://github.com/buds-lab/building-data-genome-project-2)*

- **CLF Whole Building LCA Benchmark Study v2**
  Whole-building life-cycle assessment benchmark dataset from the Carbon Leadership Forum for embodied carbon comparisons. Licensed CC BY 4.0.
  *Website: [carbonleadershipforum.org](https://carbonleadershipforum.org/clf-wblca-v2/)*

- **Archetypes for German Office Buildings (1970, 1998 and 2026)**
  One German office building archetype modeled with three era-specific envelopes (1970, 1998 and 2026) in IFC4x3, with PDF documentation, plans and EnergyPlus/OpenStudio simulation files. Licensed CC BY 4.0.
  *Website: [zenodo.org](https://zenodo.org/records/24497891)*

- **SmartLivingEPC Public Building BIM Model and Measurements**
  IFC BIM model (`DS3_TalTech_V4.ifc`) of an office and laboratory building in Tallinn paired with zipped CSV sensor and meter measurements. Licensed CC BY 4.0.
  *Website: [zenodo.org](https://zenodo.org/records/15782433)*

- **The Geometry of 884k Construction Products**
  884,008 `.obj` triangular mesh files with IFC metadata extracted from 245 public IFC files, packaged with dataset statistics in CSV. Licensed CC BY 4.0.
  *Website: [zenodo.org](https://zenodo.org/records/10730758)*

- **CRASLAB Indoor Point Cloud and BIM**
  584.7 million-point annotated indoor ASCII point cloud across 33 classes paired with an as-built IFC model (`craslabbim.ifc`). Licensed CC BY 4.0.
  *Website: [zenodo.org](https://zenodo.org/records/7948116)*

- **SUM4Re: The LiDAR dataset**
  Five target IFC models and 20 `.laz` LiDAR point clouds captured across Spain, Norway and the Netherlands for scan-to-BIM and renovation research. Licensed CC BY 4.0.
  *Website: [zenodo.org](https://zenodo.org/records/23808860)*

- **RefSite3D**
  Multi-phase construction-site dataset with planned 3D `.obj` models, synthetic and real point clouds, and object verification and semantic segmentation labels. Licensed CC BY 4.0.
  *Website: [zenodo.org](https://zenodo.org/records/20285732)*

- **ResBIM**
  Over 1,000 synthetic residential Revit models paired with floorplans for BIM generation and machine learning research. Licensed MIT.
  *GitHub: [RogerLiang0725/ResBIM](https://github.com/RogerLiang0725/ResBIM)*

- **DrafterBench**
  Benchmark of 1,920 natural-language instructions for revising civil engineering drawings, paired with reference code and evaluation scripts. Licensed MIT.
  *GitHub: [Eason-Li-AIS/DrafterBench](https://github.com/Eason-Li-AIS/DrafterBench)*

- **BIM-QA Evaluation Framework (EC3 2026)**
  Supplementary materials and evaluation dataset for the EC3 2026 paper *Enabling Cross-Study Comparison: A Framework for Automated BIM-QA Evaluation*, containing BAML LLM-judge prompts, blind human and LLM ratings, and inter-criteria correlation matrices. Licensed MIT.
  *GitHub: [sylvainHellin/ec3-2026-hellin-fuchs-nousias-borrmann](https://github.com/sylvainHellin/ec3-2026-hellin-fuchs-nousias-borrmann)*

- **CSI MEP Submittal Reference CSV**
  Open reference CSV mapping Division 21, 22, 23, and 26 MEP submittal deliverables alongside a 22-column submittal register template and standard-library Python validator. Licensed CC BY 4.0.
  *Website: [submittalprep.com](https://submittalprep.com/guides/csi-divisions-mep-submittals) · GitHub: [submittalprep-open/csi-mep-submittal-reference-csv](https://github.com/submittalprep-open/csi-mep-submittal-reference-csv)*

- **Squaremetry Floor Area Norm Benchmark**
  Open-source benchmark dataset of 3 residential floor plans with deterministic expected floor areas across 6 national measurement standards (ANSI Z765, RICS GIA, NEN 2580 / BBMI Meetinstructie, WoFlV, Loi Carrez, and Loi Boutin). Licensed CC BY 4.0.
  *GitHub: [Squaremetry/floor-area-norm-benchmark](https://github.com/Squaremetry/floor-area-norm-benchmark)*

## FAQ

### What is AECO?

AECO stands for Architecture, Engineering, Construction and Operations. It covers designing, building and running buildings and infrastructure across their whole lifecycle, from the first sketch to ongoing maintenance.

### What open-source software is available for BIM?

[IfcOpenShell](https://github.com/IfcOpenShell/IfcOpenShell) is the main open-source IFC toolkit and geometry engine, and [Bonsai](https://github.com/IfcOpenShell/IfcOpenShell/tree/HEAD/src/bonsai) (formerly BlenderBIM) builds BIM authoring on top of it inside Blender. [FreeCAD](https://www.freecad.org/) offers parametric modeling with BIM workflows, [BIMserver](https://github.com/opensourceBIM/BIMserver) stores and versions IFC models, and [Speckle](https://github.com/specklesystems/speckle-server) moves data between design tools.

### How can I read and write IFC files with open-source tools?

[IfcOpenShell](https://github.com/IfcOpenShell/IfcOpenShell) has a Python API and a C++ library, [xBIM Toolkit](https://github.com/xBimTeam/XbimEssentials) serves .NET developers, [web-ifc](https://github.com/ThatOpen/engine_web-ifc) parses IFC in JavaScript and WebAssembly, and [goifc](https://github.com/blox-eng/goifc) is a pure-Go reader.

### Are there open-source alternatives to AutoCAD and Revit?

For 2D drafting, [QCAD](https://github.com/qcad/qcad) and [LibreCAD](https://github.com/LibreCAD/LibreCAD) work with DXF files, and [LibreDWG](https://github.com/LibreDWG/libredwg) reads and writes DWG. For 3D and BIM modeling, [FreeCAD](https://www.freecad.org/) and [Bonsai](https://github.com/IfcOpenShell/IfcOpenShell/tree/HEAD/src/bonsai) cover much of the same ground.

### Which open-source tools simulate building energy performance?

[EnergyPlus](https://github.com/NatLabRockies/EnergyPlus) and [OpenStudio](https://github.com/NatLabRockies/OpenStudio) are the core simulation engines. The [Ladybug Tools](https://github.com/ladybug-tools) libraries, such as [Honeybee](https://github.com/ladybug-tools/honeybee-energy), prepare models for them from Grasshopper or Python, and [Sinergym](https://github.com/ugr-sail/sinergym) wraps EnergyPlus for reinforcement learning research.

### Which open-source tools analyze structures?

[OpenSees](https://github.com/OpenSees/OpenSees) is a framework for seismic and structural simulation, [Pynite](https://github.com/JWock82/Pynite) does 3D finite element analysis in Python, and [anaStruct](https://github.com/anastruct/anaStruct) handles 2D frames and trusses. [CalculiX](https://www.calculix.de/) and [Code_Aster](https://code-aster.org/) are general-purpose finite element solvers.

### Which open-source tools handle point clouds and drone imagery?

[CloudCompare](https://github.com/CloudCompare/CloudCompare) compares and analyzes laser-scan data, [PDAL](https://github.com/PDAL/PDAL) processes point cloud files, [Potree](https://github.com/potree/potree) renders large point clouds in the browser, and [OpenDroneMap](https://github.com/OpenDroneMap/ODM) turns drone photos into orthophotos, elevation models and 3D models.

### Which open-source GIS tools work with buildings and cities?

[QGIS](https://qgis.org/) and [GRASS GIS](https://github.com/OSGeo/grass) are full desktop GIS applications, and [GDAL](https://github.com/OSGeo/gdal) underpins most geospatial software. For 3D city models, see the [3D City Database](https://github.com/3dcitydb/3dcitydb), [CityJSON](https://github.com/cityjson/specs) and [3dfier](https://github.com/tudelft3d/3dfier).

### Is there open-source software for quantity takeoff and cost estimation?

[OpenTakeoff](https://github.com/Kentucky-ai/opentakeoff) measures quantities off construction drawings, [BidWright](https://github.com/braedonsaunders/bidwright) covers estimating from takeoff to quotes, and [OpenConstructionERP](https://github.com/datadrivenconstruction/OpenConstructionERP) combines bills of quantities, cost databases and scheduling.

### Can AI agents work with AECO tools?

Some projects expose AECO workflows to AI agents through the Model Context Protocol. [IDS MCP Server](https://github.com/vinnividivicci/ifc-ids-mcp) creates and validates buildingSMART IDS files, [Pascal Editor](https://github.com/pascalorg/editor) is a 3D building editor with MCP tools, and [OpenTakeoff](https://github.com/Kentucky-ai/opentakeoff) lets an agent drive its measuring engine.

### Are the listed tools free for commercial use?

Many are, but licenses differ. Permissive licenses such as MIT, BSD and Apache-2.0 allow commercial use with few conditions. Copyleft licenses such as GPL, LGPL and AGPL also allow it but add obligations if you redistribute the software or, for AGPL, offer it as a network service. A few entries, such as the free US Army Corps of Engineers hydrology tools, are free to use but not open source. Check each project's license before building on it.

### How do I suggest a resource for this list?

Use the [Suggest a resource form](https://github.com/awesome-aeco/Awesome-AECO/issues/new?template=suggest-resource.yml) (an automated workflow validates the links and opens a pull request for you), or open one pull request per resource following the [contribution guidelines](https://github.com/awesome-aeco/Awesome-AECO/blob/main/contributing.md).

## Related Lists

- [Awesome Civil Engineering](https://github.com/QuantumNovice/awesome-civil-engineering): software, calculators and resources for civil engineering practice.
- [Awesome Civil Engineering List](https://github.com/riponcm/awesome-civil-engineering): open-source software for structural, geotechnical, hydraulic and transportation engineering.
- [Awesome Digital Civil Engineering](https://github.com/Ayberkrk/awesome-digital-civil-engineering): open-source tools for earthquake engineering, structural health monitoring, geospatial work and infrastructure analytics.
- [Awesome BIM](https://github.com/mitevpi/awesome-bim): developer resources for BIM and Revit automation.
- [Awesome Geospatial](https://github.com/sacridini/Awesome-Geospatial): geospatial analysis tools and libraries.
- [Awesome GIS](https://github.com/sshuair/awesome-gis): GIS software, data and learning resources.
- [Awesome Open Geoscience](https://github.com/softwareunderground/awesome-open-geoscience): open-source tools across the geoscience community.
- [Awesome AI Tools for AEC](https://github.com/barbosaihan/Awesome-AEC-AI-Tools): MCP servers, AI agent skills and AI applications for architecture, engineering and construction.
- [Awesome AEC MCP Servers](https://github.com/Daviidro/awesome-aec-mcp): Model Context Protocol servers for BIM, CAD, GIS and 3D workflows.
- [Awesome BIM Datasets](https://github.com/nbharathik/awesome-bim-datasets): datasets for BIM, floor plans, point clouds and AI research in AECO.
- [Awesome CAD](https://github.com/mlightcad/awesome-cad): open-source CAD software, kernels, viewers, file parsers and libraries.
- [Awesome CadQuery](https://github.com/CadQuery/awesome-cadquery): CadQuery parametric CAD code, plugins and resources.
- [Awesome AI ArchViz](https://github.com/QuantGeekDev/awesome-ai-archviz): open-source and source-available AI tools for architectural visualization.
- [Awesome CAD Agent](https://github.com/pando-ai-labs/awesome-cad-agent): AI agents, tools, file formats and research for automating CAD design.

## Contribute

Contributions welcome! Read the [contribution guidelines](https://github.com/awesome-aeco/Awesome-AECO/blob/main/contributing.md) first.

- **Support the list:** If this directory saved you time, [star `awesome-aeco/Awesome-AECO` on GitHub](https://github.com/awesome-aeco/Awesome-AECO) and share it with your team.
- **Featured in Awesome AECO badge:** If your project is listed, embed the [Featured in Awesome AECO badge](https://github.com/awesome-aeco/Awesome-AECO/tree/main/badges) in your README so visitors can discover related open-source AECO tools.

## License

[![CC0](https://licensebuttons.net/p/zero/1.0/88x31.png)](https://creativecommons.org/publicdomain/zero/1.0/)

To the extent possible under law, the contributors have waived all copyright and related or neighboring rights to the curated list content. See [LICENSE](LICENSE).

The **Awesome AECO** name, logos, badges, and visual brand assets are excluded from the CC0 dedication and are governed by [TRADEMARK.md](TRADEMARK.md).
