
# Pond Life Discovery Window

## Project Description

Pond Life Discovery Window is an interactive Python Tkinter
desktop application that allows users to explore a virtual
pond and discover hidden aquatic creatures and objects.

Users move a magnifying glass over the pond scene to reveal
hidden items and add them to a discovery list.

## Technologies Used

- Python 3
- Tkinter
- Object-Oriented Programming
- Canvas Graphics
- Event Handling
- Math Module

## Features

1. Interactive pond visualization.
2. Magnifier viewport.
3. Hidden aquatic creatures.
4. Fish, frog, turtle, dragonfly and other objects.
5. Mouse-based scene exploration.
6. Adjustable magnifier size.
7. Discovery counter.
8. Discovered objects list.
9. Reset discovery functionality.
10. Completion notification.

## Project Structure

pond-life-discovery-window/

- main.py
- README.md
- IBMBobUsage.md

## Installation

1. Install Python 3.
2. Download or copy the project folder.
3. Open the folder in VS Code.
4. Open the terminal.
5. Run:

   python main.py

Tkinter is included with most standard Python installations.
On some Linux systems, install the python3-tk package.

## How to Use

1. Launch the application.
2. Observe the pond scene.
3. Move the mouse over the pond.
4. Use the magnifier to discover hidden creatures.
5. Observe the discovery counter.
6. Check the discovered objects list.
7. Adjust magnifier size using the slider.
8. Click Reset Discovery to restart.

## Discovery Logic

The application stores the coordinates of hidden objects.

When the user moves the magnifier, the application
calculates the distance between the magnifier center
and each hidden object.

If an object falls within the magnifier radius,
it is added to the discovered list.

The distance formula is:

distance = sqrt((x2-x1)^2 + (y2-y1)^2)

## Project Purpose

This project demonstrates Python GUI development,
mouse events, coordinate calculations, object detection
based on distance, and interactive visualization.

## Future Improvements

- Add more pond creatures.
- Add sound effects.
- Add multiple pond environments.
- Add different magnifier shapes.
- Save discovery history.
- Add more detailed creature information.

## Author

IBM Bob Project - Set 2
