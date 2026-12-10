# PFT Navigator Designs

Designs: [Figma](https://www.figma.com/design/nF6y5i40ezSFQVI5zOSS9M/PFT-Navigator-UI---Team-16)

## How was the scope picked?

We used the official PFT first-floor plan to map out the classrooms and outline the area around the Commons. We picked this section because it has a mix of classrooms, computer labs, Panera, and the Commons, where students already spend time. Focusing on one area keeps the project manageable while we work on search, room selection, and department highlighting.

## Scope

- PFT 1375 (Panera Bread)
- PFT 1350 (Campus Computer Lab)
- PFT Commons
- PFT 1280 (Student Leadership Incubator)
- PFT 1278 (Student Leadership Conference)
- PFT 1233 (CM Surveying Studio)
- PFT 1237 (Chem Eng Grad Computer Lab)
- PFT 1245
- PFT 1225
- PFT 1232
- PFT 1236
- PFT 1240
- PFT 1244 (Seminar Classroom)
- PFT 1246 (Computer Classroom)
- PFT 1221
- PFT 1218
- PFT 1216
- PFT 1212
- PFT 1253

## Palette

The Navigator's colors live in `unreal/PFTNavigator/Source/PFTNavigator/Private/PFTPalette.h`, so the panel, room marker, and walking map always match.

### Main colors

- **LSU Purple (`#461D7C`):** Control buttons (with white text), the panel heading, the destination caption in the directions, the walking route line, and the edge of the destination diamond.
- **LSU Gold (`#FDD023`):** Things you've picked or should do next: the selected search result and its Selected tag, the Walk there button, the next class in My classes, the room marker label, and the center of the destination diamond.
- **Ink (`#1C1526`):** Text, including text on gold.
- **Marker Blue (`#1E4D8E`):** The You arrow on the walking map and its legend symbol, so you never mistake it for part of the purple route.

### Panel colors

- **Panel (`#FAF8FD`, slightly see-through):** Navigator panel background.
- **Outline (`#D5CAE4`):** Panel border.
- **Result (`#EDE7F7`):** Search results and My classes rows that aren't selected.
- **Muted Ink (`#58496C`):** Status messages, so they read as quieter than the main text.

### Walking map colors

- **Map background (`#F5F3F9`):** Fills the map frame.
- **Walkable floor (`#CEC6DE`):** Areas you can walk on.
- **Map frame (`#9687B4`):** Outline around the map.

The walking map colors are written directly in `PFTRouteMap.cpp` and `PFTRoutes.cpp`, not in `PFTPalette.h`.

### Designed but not built yet

- **Lavender (`#B9A4DA`):** Department highlights from the Department highlight wireframe. Searching for a department lists its office and professors, but nothing is highlighted in lavender yet.

## Wireframes

- On-screen controls + room numbers
- Search menu
- No results + nothing selected
- Hover state
- Department highlight
- Color palette applied
- Scope map

## Walking Map

The walking map shows up in the route preview and while you're walking a route. It's a top-down view of the first floor with the route drawn on top.

- **Floor:** Walkable areas are light purple (`#CEC6DE`) on a lighter background (`#F5F3F9`), with a purple-gray frame (`#9687B4`) around the whole map.
- **Route:** A thick LSU Purple line from where you are to the room. If you walk off the route, the line starts from the closest point on it instead of cutting across from you.
- **Destination:** A gold diamond with a purple edge, big enough to spot without hunting for it.
- **You:** A blue (`#1E4D8E`) arrowhead with a white outline that points the way you're facing. It's blue so it doesn't blend into the purple route.
- **Landmark:** When the route passes a landmark (like the Zone 1200 sign), the map shows a small dot with a bold white label. The label moves so it doesn't cover the dot or the route, and only the dot shows if there's no room for the label.
- **Legend:** Under the map it says Floor 1, ▲ You, and ◆ Destination. Each symbol is the same color as on the map.

### Zoom and views

- The map zooms in to fit the route with some space around it. It never zooms in too far, so even a short route shows enough of the floor to get your bearings.
- **Full floor** zooms out to the whole floor, and **Focus route** zooms back in.
- **Show steps** swaps the map for a written list of turns, and **Show map** switches back.
- The view stays put while you walk and only reframes when you get a new route.
