# Gym Equipment Repair Tracker
## Curdt Cecil - CIS153 - Data Structures Final Project

### Overview
This Python app will help a gym keep track of equipment and any
repair requests a machine may need. The Tkinter interface allows for equipment to be registered, searched, and have repair requests submitted. Repairs are completed in the order recieved.

### Features
- Add equipment with unique ID, name, and a location.
- Find equipment by ID.
- Submit repair requests for equimpent registered in app.
- Complete the oldest repair first.
- All equipment displayed by ID in sorted order.
- Field validation and duplicate ID rejection.

### Data Structures
**Hash table:** Stores equipment by unique ID. Modulo operator is used to select a bucket and deal with collisions.

**FIFO queue:** Repair requests are stored in first-in, first-out basis. Enqueue() will add a new request and old requests are removed with dequeue().

### Sorting Algorithm
Insertion sort will order the equipment by ID.

### Requirements
- Python 3
- Tkinter

### Running the App
Using a terminal in the app's folder, open the program.

### Using the Application
1. Add equipment by entering a unique positive ID, name, and location.
2. Use Find Equipment to look up an equipment ID.
3. Use View All Equipment to display equipment sorted by ID.
4. Enter an existing equipment ID and a problem description to request a repair.
5. Click Complete Next Repair to remove the oldest pending request.

Completing a repair removes the request from the queue but keeps the
equipment registered.