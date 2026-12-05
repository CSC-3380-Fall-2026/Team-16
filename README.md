# PFT Navigator · Team 16

PFT Navigator helps students find rooms and classes in Patrick F. Taylor Hall and follow first-floor walking directions in Unreal Engine 5.8.

## Run the Windows demo

1. Get the Windows demo ZIP from the team and extract the entire archive.
2. Open the extracted `Windows` folder and double-click **Play PFT Demo Offline.cmd**.
3. Choose **Skip tour**, search for **Commons**, select **PFT Commons**, and choose **Walk there**. Follow the gold arrows with **WASD**. Hold the left mouse button in the scene to look around.

If Windows reports a missing Visual C++ runtime, run `Engine\Extras\Redist\en-us\vc_redist.x64.exe` from the extracted `Windows` folder and relaunch. See [Navigator controls and class search](docs/navigator-plugin.md) for more ways to use the demo.

## Build the Windows demo from source

The GitHub repo contains the Navigator plugin, data, tools, and tests. LSU Perforce supplies the Unreal project, building assets, and shared `DigitalTwinTools` plugin.

<details>
<summary>Windows setup and build commands</summary>

1. Follow the [Unreal setup](docs/unreal-setup.md) and [Perforce setup](docs/perforce-setup.md). Install Python **3.10+** and sync both the Unreal project and shared plugin.
2. Create a pending Perforce changelist. Close Unreal Editor and any running demo.
3. From the root of this Git checkout, set `$Project` to your synced `.uproject` file and run the commands below. Resolve any Perforce conflicts before running the installer.

```powershell
$Project = 'C:\path\to\PFTDigitalTwin.uproject'
$Change = Read-Host 'Pending Perforce changelist number'

Push-Location (Split-Path -Parent $Project)
p4 unshelve -s 42426 -c $Change
Pop-Location

python tools/install_navigator.py $Project --changelist $Change
python tools/install_navigator.py $Project --check
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\tools\package_first_floor_demo.ps1 `
    -Project $Project -FullCook -VerifyOffline -ArchiveDirectory "$env:USERPROFILE\PFTDemo"
```

When the build finishes, open `PFTDemo\Windows` in your user folder and run **Play PFT Demo Offline.cmd**. See the [first-floor build guide](docs/first-floor-build.md) for custom engine paths, cook reuse, and troubleshooting.

</details>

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

## Run checks

From the Git checkout, run the directory validator and Python tests.

```powershell
python tools/validate_data.py
python -m unittest discover -s tools
```

From the packaged `Windows` folder, run the offline checks with the game closed.

```powershell
& '.\Play PFT Demo.cmd' verifyoffline
```

## Team and design

| Role | Member |
| --- | --- |
| Project Manager | Jayden Hong (jaydenhongfails) |
| Communications Lead | Josemaria Ramos (jramo18) |
| Git Master | Malek Badawi (malekbadawi21) |
| Design Lead | Claire Bonius (claire-coded) |
| Quality Assurance | Laila Holland (lailaholland) |

[Design in Figma](https://www.figma.com/design/nF6y5i40ezSFQVI5zOSS9M/PFT-Navigator-UI---Team-16) · [Design notes](docs/design.md) · [Code standards](docs/style-guide.md) · [Git workflow](docs/git-workflow.md)
