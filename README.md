# PFT Navigator · Team 16

## Members

| Role | Name | GitHub username |
| --- | --- | --- |
| Project Manager | Jayden Hong | [jaydenhongfails](https://github.com/jaydenhongfails) |
| Communications Lead | Josemaria Ramos | [jramo18](https://github.com/jramo18) |
| Git Master | Malek Badawi | [malekbadawi21](https://github.com/malekbadawi21) |
| Design Lead | Claire Bonius | [claire-coded](https://github.com/claire-coded) |
| Quality Assurance | Laila Holland | [lailaholland](https://github.com/lailaholland) |

## About Our Software

PFT Navigator helps students find rooms, departments, and selected Fall 2026 CSC classes in Patrick F. Taylor Hall. Students can preview rooms and follow first-floor walking routes with a map, turn instructions, and animated arrows.

The interface, directory search, and routing run together in Unreal Engine. The Navigator reads JSON files from the plugin, so its search and walking directions work locally. GitHub holds the plugin source, data, and tools. LSU Perforce holds the Unreal project, building assets, and shared `DigitalTwinTools` plugin.

## Platforms Tested On

| Platform | What was tested |
| --- | --- |
| Windows 10 x64 | Full Unreal Editor build and first-floor Windows demo, including room search, guided walking, arrival, and rerouting. [Windows verification](docs/first-floor-build.md) |
| macOS | Navigator plugin build and Unreal editor tests, plus a search and room-preview smoke test in the twin. [Mac test report](https://github.com/CSC-3380-Fall-2026/Team-16/pull/28) |
| Linux | Python tests and directory validation on GitHub Actions. [CI workflow](.github/workflows/validate-data.yml) |

## Important Links

- [Kanban board](#project-kanban) with the original 10 cards, point values, and outcomes
- [Figma designs](https://www.figma.com/design/nF6y5i40ezSFQVI5zOSS9M/PFT-Navigator-UI---Team-16) and [design notes](docs/design.md)
- [Code standards](docs/style-guide.md) and [Git workflow](docs/git-workflow.md)

## How to Run Dev and Test Environment

Use **Windows x64** for the full walkthrough. Before starting, ask the project contact for your own LSU Perforce account, access to the project and shared plugin depots, and access to shelf `42426`, which contains the first-floor map and settings. The terminal directory and data checks below run from the GitHub clone with just Git and Python.

### Dependencies

| Tool | Version | What it is for |
| --- | --- | --- |
| Git for Windows | 2.x, tested with 2.39 | Clone the repository |
| Python | 3.10 or later, tested with 3.11 locally and 3.12 in CI | Install the Navigator plugin, run directory search, and run tests |
| Unreal Engine | 5.8, tested with 5.8.3 | Compile and run the C++ project in the editor |
| Visual Studio Community or standalone Build Tools | 2026 (18.x) with MSVC 14.50 x64/x86, Windows SDK 10.0.26100.0, and .NET Framework 4.8 SDK and targeting pack | Compile Unreal C++ on Windows |
| Perforce P4V and P4 CLI | P4V 2026.3 and CLI 2026.1 tested | Create a workspace, sync assets, and apply the first-floor shelf |
| Windows PowerShell | 5.1, included with Windows | Run the setup and build commands |
| Visual Studio Code | Optional, tested with 1.142 | Edit the plugin and tools |

### Downloading Dependencies

1. Install [Git for Windows](https://git-scm.com/install/windows) and [Python for Windows](https://www.python.org/downloads/windows/). Choose the Windows 64-bit Python installer and enable **Add python.exe to PATH**.
2. Install the [Epic Games Launcher and Unreal Engine](https://dev.epicgames.com/documentation/en-us/unreal-engine/install-unreal-engine?application_version=5.8). In **Unreal Engine > Library**, add and install **5.8**. Keep the installation path for the build step. Unreal Engine is available for [student use](https://www.unrealengine.com/students-and-schools).
3. Install free [Visual Studio Community 2026](https://visualstudio.microsoft.com/vs/community/) and select **Desktop development with C++**. In **Individual components**, check the MSVC 14.50 x64/x86 toolset, Windows SDK 10.0.26100.0, and both the .NET Framework 4.8 SDK and targeting pack. You can use an existing [standalone Build Tools installation](https://visualstudio.microsoft.com/downloads/) with the same components. [Epic's UE 5.8 compiler requirements](https://dev.epicgames.com/documentation/en-us/unreal-engine/setting-up-visual-studio-development-environment-for-cplusplus-projects-in-unreal-engine?application_version=5.8)
4. Install [P4V and the P4 command-line client](https://help.perforce.com/helix-core/quickstart/current/Content/quickstart/install-p4v.html). In the Windows installer, select **P4V** and **Command-Line Client (P4)**. Open a new Windows PowerShell window after installing the tools.

The Python tools use the standard library. The source workflow uses PowerShell and Unreal Editor. For editing in free [VS Code](https://code.visualstudio.com/download), these are the optional project extensions.

| VS Code extension | Marketplace ID | Tested version |
| --- | --- | --- |
| C/C++ | `ms-vscode.cpptools` | 1.34.4 |
| Perforce | `perforcesoftware.p4vscode` | 2026.1.0 |
| Python | `ms-python.python` | 2026.10.0 |
| Pylance | `ms-python.vscode-pylance` | 2026.4.1 |
| Python Debugger | `ms-python.debugpy` | 2026.6.0 |
| Python Environments | `ms-python.vscode-python-envs` | 1.40.0 |

Open **Extensions** in VS Code and paste an ID into the search box to install it. The Python extension can install its companion extensions automatically.

### Commands

Run the blocks in order in the same **Windows PowerShell** window. The Git clone and the Perforce workspace are separate folders.

#### 1. Clone and test the repository

```powershell
git --version
python --version

git clone --branch main https://github.com/CSC-3380-Fall-2026/Team-16.git
Set-Location .\Team-16

python tools/directory_search.py "Commons"
python tools/validate_data.py
python -m unittest discover -s tools
```

The first Python command should list **PFT Commons**. These commands exercise the repository's source and data while you arrange Perforce access. For team development, run `git switch dev` before installing the plugin.

#### 2. Create and sync the Perforce workspace

In P4V, connect to `ssl:helixcore.cct.lsu.edu:1818` using your LSU Perforce username. Choose **Connection > New Workspace** in P4V and create a [workspace](https://help.perforce.com/helix-core/server-apps/p4v/current/Content/P4V/using.workspaces.html) with a short local root such as `PFTWorkspace` in your Windows user folder. In **Workspace Mappings**, switch to the text view and enter the following mappings. Replace `YOUR_P4_WORKSPACE` on both lines with the workspace name you chose.

```text
//PFTDigitalTwin/pft-navigator/PFTDigitalTwin/... //YOUR_P4_WORKSPACE/pft-navigator/PFTDigitalTwin/...
//DMAEDigitalTwin/main/DigitalTwin/Plugins/DigitalTwinTools/... //YOUR_P4_WORKSPACE/pft-navigator/PFTDigitalTwin/Plugins/DigitalTwinTools/...
```

Back in PowerShell, run `p4 -V` to confirm the CLI is installed. If the command is unavailable, add the P4 installation folder (usually `C:\Program Files\Perforce`) to your Windows PATH and reopen PowerShell in the Git checkout. Change `$P4Root` below if you chose a different workspace root, then enter your username and workspace name when prompted.

```powershell
$P4Root = Join-Path $env:USERPROFILE 'PFTWorkspace'
$env:P4PORT = 'ssl:helixcore.cct.lsu.edu:1818'
$env:P4USER = Read-Host 'LSU Perforce username'
$env:P4CLIENT = Read-Host 'Perforce workspace name'

$ProjectDir = Join-Path $P4Root 'pft-navigator\PFTDigitalTwin'
$Project = Join-Path $ProjectDir 'PFTDigitalTwin.uproject'
$SharedPlugin = Join-Path $ProjectDir 'Plugins\DigitalTwinTools\DigitalTwinTools.uplugin'

p4 -d $P4Root login
p4 -d $P4Root where $Project
p4 -d $P4Root where $SharedPlugin
p4 -d $P4Root sync '//PFTDigitalTwin/pft-navigator/PFTDigitalTwin/...' '//DMAEDigitalTwin/main/DigitalTwin/Plugins/DigitalTwinTools/...'
```

The `where` commands should map both files into your Perforce workspace. Confirm the sync finishes successfully before moving on. If either path is unmapped or access is denied, check the view and ask the project contact to verify your depot permissions. [Project Perforce setup](docs/perforce-setup.md)

#### 3. Apply the map and install the Navigator source

Start with a clean Perforce workspace and create a pending changelist for the demo. The command below opens the changelist form in Notepad. Replace the placeholder description with `Local PFT Navigator setup`, then save and close the form. Note the changelist number printed by `p4 change`.

```powershell
$env:P4EDITOR = 'notepad.exe'
p4 -d $ProjectDir change
```

Keep PowerShell in the Git checkout. Enter the changelist number to apply the shelf and install the plugin from the clone.

```powershell
$Change = Read-Host 'Pending Perforce changelist number'
p4 -d $ProjectDir unshelve -s 42426 -c $Change
if ($LASTEXITCODE -ne 0) { throw 'Resolve the Perforce shelf error before continuing.' }

python tools/install_navigator.py $Project --changelist $Change
if ($LASTEXITCODE -ne 0) { throw 'Fix the Navigator install error before continuing.' }

python tools/install_navigator.py $Project --check
```

Keep this changelist pending for local development. The install check confirms that the Unreal project has the Navigator source and data from your Git checkout.

#### 4. Compile from source and play in Unreal Editor

Close Unreal Editor before building. Set `$EngineRoot` to your UE 5.8 install folder. The build compiles the Windows editor target, including the Navigator plugin installed in step 3.

```powershell
$EngineRoot = 'C:\Program Files\Epic Games\UE_5.8'
$Receipt = Join-Path $ProjectDir 'Binaries\Win64\PFTDigitalTwinEditor.target'
if ((Test-Path -LiteralPath $Receipt) -and (Get-Item -LiteralPath $Receipt).IsReadOnly) {
    p4 -d $ProjectDir edit -c $Change $Receipt
    if ($LASTEXITCODE -ne 0) { throw 'Check out the generated build receipt before building.' }
}

& "$EngineRoot\Engine\Build\BatchFiles\Build.bat" PFTDigitalTwinEditor Win64 Development "-Project=$Project" -WaitMutex
if ($LASTEXITCODE -ne 0) { throw 'Fix the Unreal build error before opening the editor.' }

& "$EngineRoot\Engine\Binaries\Win64\UnrealEditor.exe" $Project
```

1. Wait for the editor to finish loading. If needed, open `Content/Level/PFTFirstFloorComplete` in the **Content Drawer**.
2. Click **Play** in the editor toolbar and choose **Skip tour**. In Navigator, search **Commons**, select **PFT Commons**, and choose **Walk there**.
3. Follow the gold arrows with **WASD**. Hold the left mouse button in the scene to look around.

After editing the plugin or JSON in Git, stop Play, close Unreal Editor, then repeat the **install**, **check**, and **build** commands. See the [Navigator controls](docs/navigator-plugin.md) for class search and previews and the [first-floor build guide](docs/first-floor-build.md) for troubleshooting and packaging.

## Project Kanban

The 10 cards and 30 points below come from Jayden Hong's original project plan. The two Unity cards were carried out in Unreal Engine 5.8.

| Task | Original card | Points | Status | Project outcome |
| --- | --- | ---: | --- | --- |
| 1 | Get everyone set up on Perforce server | 3 | Local setup verified | Documented LSU Perforce access and verified the local workspace. Each teammate's access still needed individual confirmation. [Perforce setup](docs/perforce-setup.md) |
| 2 | Import digital twin in Unity | 1 | Done in Unreal | Opened and built the existing twin in UE 5.8 and created a standalone first-floor demo map. [Unreal setup](docs/unreal-setup.md), [first-floor map](docs/first-floor-build.md) |
| 3 | Create course and room JSON structure | 4 | Done | Defined and validated the directory format. Added room, faculty, department, and selected Fall 2026 CSC lecture data. [Data format and sources](docs/data-schema.md) |
| 4 | Implement JSON loading in Unity | 2 | Done in Unreal | The Navigator plugin loads, validates, and searches the local JSON directory. [Unreal directory loader](https://github.com/CSC-3380-Fall-2026/Team-16/pull/7) |
| 5 | Connect search results to rooms | 3 | Done | Linked room and class results to mapped locations and added room previews. Students can filter classes by instructor and meeting time and save them in My classes. [Room markers](https://github.com/CSC-3380-Fall-2026/Team-16/pull/8), [Navigator controls](docs/navigator-plugin.md) |
| 6 | Implement 3D exploration controls | 4 | Done | Added a search panel, a flying exploration camera, and a control to return to first-person movement. The demo pass improved the panel and map at 720p. [Exploration controls](https://github.com/CSC-3380-Fall-2026/Team-16/pull/9), [demo integration](https://github.com/CSC-3380-Fall-2026/Team-16/pull/115) |
| 7 | Develop room A to room B routing system | 4 | Done for the first floor | Built a walking graph for supported first-floor destinations and added route previews, an estimated walk time, and automatic rerouting. [Walking directions](docs/navigator-plugin.md) |
| 8 | Add first-person guide | 4 | Done for the first floor | Added animated arrows, turn instructions, a walking map, and arrival feedback. [Guided walking](https://github.com/CSC-3380-Fall-2026/Team-16/pull/72), [demo integration](https://github.com/CSC-3380-Fall-2026/Team-16/pull/115) |
| 9 | Test all features | 2 | Windows demo verified | Added Python and Unreal tests and packaged offline walkthroughs for startup, room search, guided arrival, and rerouting. [Build and verification](docs/first-floor-build.md) |
| 10 | Fix all errors | 3 | Demo fixes shipped | Fixed missing materials, input and preview problems, and guidance issues found while preparing the demo. [Map fixes](docs/first-floor-build.md), [route fixes](https://github.com/CSC-3380-Fall-2026/Team-16/pull/132) |

## Optional Packaged Windows Demo

If you already have the demo ZIP from the team, extract it, open the `Windows` folder, and double-click **Play PFT Demo Offline.cmd**. Choose **Skip tour** and search for **Commons**. If Windows reports a missing Visual C++ runtime, run `Engine\Extras\Redist\en-us\vc_redist.x64.exe` from the same folder and relaunch.
