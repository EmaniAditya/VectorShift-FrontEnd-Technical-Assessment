# Quick Start Guide

## Prerequisites
- Node.js (v14+) and npm
- Python (v3.8+) and pip

## Setup and Run

### Step 1: Backend Setup
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```
Backend will run at: `http://localhost:8000`

### Step 2: Frontend Setup (New Terminal)
```bash
cd frontend
npm install
npm start
```
Frontend will open at: `http://localhost:3000`

## Testing the Application

### Create a Simple Pipeline
1. Drag an **Input** node onto the canvas
2. Drag a **Text** node onto the canvas
3. Drag an **Output** node onto the canvas
4. Connect them: Input → Text → Output

### Test Text Node Variables
1. Click on the Text node
2. Enter: `"Hello {{name}}, your balance is {{amount}}"`
3. Notice two new handles appear on the left side (for `name` and `amount`)
4. The node automatically resizes as you type

### Test the Submit Button
1. Create the pipeline above
2. Click "Submit Pipeline" button
3. See alert with:
   - Number of nodes (3)
   - Number of edges (2)
   - Is DAG: Yes

### Test Cycle Detection
1. Create a cycle: Input → Text → LLM → (back to Input)
2. Click "Submit Pipeline"
3. See "Is DAG: No" in the alert

## All Features Implemented ✅

### Part 1: Node Abstraction ✅
- Created `BaseNode.js` as abstract base component
- Refactored all 4 original nodes to use BaseNode
- Created 5 new nodes: Filter, Transform, Validator, Aggregator, Splitter

### Part 2: Styling ✅
- Modern gradient-based design
- Unique colors for each node type
- Smooth hover effects
- Responsive layout
- Professional typography

### Part 3: Text Node Logic ✅
- Dynamic sizing based on text content
- Variable detection with `{{variableName}}` syntax
- Automatic handle creation for variables
- Variable validation (JavaScript identifier rules)

### Part 4: Backend Integration ✅
- Frontend sends nodes and edges via POST request
- Backend detects DAG using Kahn's algorithm
- Returns node count, edge count, and DAG status
- User-friendly alert display

## Troubleshooting

### Backend connection fails
- Make sure backend is running on `http://localhost:8000`
- Check that CORS is enabled (it is in our code)
- Verify no firewall issues

### Variables not appearing in Text node
- Make sure variable names follow JavaScript identifier rules
- Variable name must start with letter or underscore
- Use double curly brackets: `{{variableName}}`

### Nodes not showing styling
- Make sure CSS files are imported correctly
- Check browser console for any errors
- Try `npm install` again in frontend folder

## Project Files

Key files to understand:

1. **frontend/src/nodes/BaseNode.js** - The abstraction layer
2. **frontend/src/submit.js** - Backend integration
3. **backend/main.py** - DAG detection algorithm
4. **frontend/src/styles/nodes.css** - All styling
5. **frontend/src/nodes/textNode.js** - Variable parsing logic

Enjoy building pipelines! 🚀
