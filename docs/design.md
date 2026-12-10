# PFT Navigator Designs

Designs: [Figma](https://www.figma.com/design/nF6y5i40ezSFQVI5zOSS9M/PFT-Navigator-UI---Team-16)

## How was the scope picked?

We used the official PFT first-floor plan to map out the classrooms and outline the area around the Commons. We picked this section because it has a mix of classrooms, computer labs, Panera, and the Commons, where students already spend time. Focusing on one area keeps the project manageable while we work on search, room selection, and department highlighting.

## Scope

The original scope was the rooms around the Commons. It grew as we built search and walking routes, and now matches `data/rooms.json`.

### First floor (29 places)

Every first-floor place can be searched and has a walking route.

- PFT Commons
- PFT 1100 - Roy O. Martin Auditorium
- PFT 1120 - Chemical Engineering High Bay
- PFT 1140
- PFT 1200
- PFT 1202 - Longwell Classroom
- PFT 1206
- PFT 1212
- PFT 1216
- PFT 1218
- PFT 1221
- PFT 1225
- PFT 1232
- PFT 1233 - CM Surveying Studio
- PFT 1236
- PFT 1237 - Chem Eng Grad Computer Lab
- PFT 1240
- PFT 1244 - Seminar Classroom
- PFT 1245
- PFT 1246 - Computer Classroom
- PFT 1253
- PFT 1258
- PFT 1259 - Capstone West
- PFT 1263
- PFT 1278 - Student Leadership Conference
- PFT 1280 - Student Leadership Incubator
- PFT 1340 - Capstone East
- PFT 1350 - Campus Computer Lab
- PFT 1375 - Panera Bread

### Third floor (39 offices)

Faculty and department offices for Computer Science and Engineering, Electrical and Computer Engineering, Chemical Engineering, Civil and Environmental Engineering, Mechanical and Industrial Engineering, and Construction Management. They come up in faculty and department searches, but walking routes only cover the first floor.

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