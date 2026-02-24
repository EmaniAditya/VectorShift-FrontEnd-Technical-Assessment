# Visual Reference Guide

## Part 1: Node Abstraction Pattern

### Before (Without Abstraction)
```javascript
// inputNode.js - 45 lines
export const InputNode = ({ id, data }) => {
  const [currName, setCurrName] = useState(data?.inputName || '');
  // ... setup code
  return (
    <div style={{width: 200, height: 80, border: '1px solid black'}}>
      <div><span>Input</span></div>
      <div>
        <label>
          Name:
          <input value={currName} onChange={...} />
        </label>
        <label>
          Type:
          <select value={inputType} onChange={...}>...</select>
        </label>
      </div>
      <Handle type="source" position={Position.Right} id={`${id}-value`} />
    </div>
  );
}

// llmNode.js - 35 lines
export const LLMNode = ({ id, data }) => {
  return (
    <div style={{width: 200, height: 80, border: '1px solid black'}}>
      <Handle type="target" position={Position.Left} id={`${id}-system`} />
      <Handle type="target" position={Position.Left} id={`${id}-prompt`} />
      <div><span>LLM</span></div>
      <div><span>This is a LLM.</span></div>
      <Handle type="source" position={Position.Right} id={`${id}-response`} />
    </div>
  );
}

// ... repeat for Output and Text
// TOTAL: ~160 lines for 4 nodes + styling duplication
```

### After (With Abstraction)
```javascript
// BaseNode.js - 40 lines (shared by all)
export const BaseNode = ({
  title,
  children,
  handles = [],
  width = 220,
  height = 120,
  color = '#ffffff'
}) => {
  return (
    <div className="base-node" style={{width, height, backgroundColor: color}}>
      {handles.filter(h => h.type === 'target').map(h => <Handle key={h.id} />)}
      {title && <div className="node-header">{title}</div>}
      <div className="node-content">{children}</div>
      {handles.filter(h => h.type === 'source').map(h => <Handle key={h.id} />)}
    </div>
  );
};

// inputNode.js - 25 lines
export const InputNode = ({ id, data }) => {
  const [currName, setCurrName] = useState(data?.inputName || '');
  const [inputType, setInputType] = useState(data.inputType || 'Text');
  
  const handles = [{ id: `${id}-value`, type: 'source' }];
  
  return (
    <BaseNode title="Input" handles={handles} color="#E8F5E9">
      <div className="node-field">
        <label>
          Name:
          <input value={currName} onChange={...} className="input-field" />
        </label>
      </div>
      <div className="node-field">
        <label>
          Type:
          <select value={inputType} onChange={...}>...</select>
        </label>
      </div>
    </BaseNode>
  );
}

// llmNode.js - 20 lines
export const LLMNode = ({ id, data }) => {
  const handles = [
    { id: `${id}-system`, type: 'target', style: {top: '33%'} },
    { id: `${id}-prompt`, type: 'target', style: {top: '66%'} },
    { id: `${id}-response`, type: 'source' },
  ];
  
  return (
    <BaseNode title="LLM" handles={handles} color="#E3F2FD">
      <div className="node-info">
        <span>Language Model</span>
      </div>
    </BaseNode>
  );
}

// TOTAL: ~100 lines for 4 nodes + shared styling
// REDUCTION: ~40% less code!
```

### Benefits Visualization
```
Code Reduction per Node:
Before: [████████████████████ ] 45 lines
After:  [████████████          ] 25 lines

Styling Changes:
Before: Change 4 files (duplication)
After:  Change 1 file (BaseNode) ✓

Time to Create New Node:
Before: [████████████████████ ] 15 minutes
After:  [████████████          ] 5 minutes

Bug Fix Speed:
Before: Fix in each file
After:  Fix once in BaseNode ✓
```

---

## Part 2: Styling System

### Color Palette Visualization

```
INPUT NODE          OUTPUT NODE         LLM NODE
┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐
│   INPUT         │ │   OUTPUT        │ │   LLM           │
│ ───────────────│ │ ───────────────│ │ ───────────────│
│ Name:          │ │ Name:          │ │ System Input  │
│ [text field]   │ │ [text field]   │ │ ───────────   │
│                 │ │                 │ │ Prompt Input  │
│ Type: [drop▼]  │ │ Type: [drop▼]  │ │ ───────────   │
└─────────────────┘ └─────────────────┘ │ ═════════════ │
 Green Gradient     Pink Gradient      Blue Gradient
 (Input Data)       (Output Data)       (Processing)

TEXT NODE           FILTER NODE         TRANSFORM NODE
┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐
│   TEXT          │ │   FILTER        │ │   TRANSFORM     │
│ ───────────────│ │ ───────────────│ │ ───────────────│
│ [textarea]      │ │ Condition:     │ │ Operation:     │
│ {{variables}}   │ │ [contains   ▼] │ │ [uppercase  ▼] │
│                 │ │ Value:         │ │                 │
│                 │ │ [text field]   │ │                 │
└─────────────────┘ └─────────────────┘ └─────────────────┘
 Orange Gradient    Purple Gradient    Teal Gradient
 (Text/Template)    (Data Filtering)   (Data Transform)

And 3 more nodes: Validator, Aggregator, Splitter
```

### Hover Effects
```
Normal State:
┌──────────────────────┐
│ Node Title           │
├──────────────────────┤
│ Node Content         │
└──────────────────────┘
Shadow: light

Hover State:
   ╔══════════════════════╗  ← Border color changes
   ║ Node Title           ║  ← Lifted 2px up
   ╠══════════════════════╣
   ║ Node Content         ║
   ╚══════════════════════╝
   
Shadow: darker & larger
Transform: translateY(-2px)
Transition: 0.3s ease
```

---

## Part 3: Text Node Variables

### Variable Detection Flow

```
User Input:
┌─────────────────────────────────────────────────────────┐
│ Welcome {{username}}, your balance is {{account_balance}} │
└─────────────────────────────────────────────────────────┘
                           ↓
                    Regex Pattern Match
                    /\{\{([a-zA-Z_][a-zA-Z0-9_]*)\}\}/g
                           ↓
            Extracted Variables: ["username", "account_balance"]
                           ↓
              Handle Generation for Each Variable
                           ↓
    ●←─[username]      TEXT NODE         [output]─→●
    ●←─[account_balance]
                           ↓
           Node automatically resizes based on content
```

### Dynamic Sizing

```
Initial State (with placeholder "{{input}}"):
┌────────────────────┐
│ Text               │
├────────────────────┤
│ {{input}}          │
│ Variables: input   │
└────────────────────┘
W: 220px, H: 120px

After User Types:
┌─────────────────────────────────────────────────────────┐
│ Text                                                     │
├─────────────────────────────────────────────────────────┤
│ Welcome {{username}}, your balance is {{account_balance}} │
│ We are happy to see you today!                           │
│ Variables: username, account_balance                     │
└─────────────────────────────────────────────────────────┘
W: 380px, H: 145px ← Auto-adjusted!

Sizing Algorithm:
Width:  max(220, min(400, 70 + maxLineLength × 8))
Height: max(120, 80 + numLines × 25)
```

### Variable Validation

```
Valid Variable Names:
✓ {{name}}          - starts with letter
✓ {{_internal}}     - starts with underscore
✓ {{var123}}        - contains numbers
✓ {{userName}}      - camelCase OK
✓ {{user_name}}     - snake_case OK

Invalid Variable Names:
✗ {{123name}}       - starts with number
✗ {{user-name}}     - contains hyphen
✗ {{user.name}}     - contains dot
✗ {{user name}}     - contains space
✗ {{user@name}}     - contains special char
```

---

## Part 4: Backend Integration

### Request/Response Flow

```
Frontend                           Backend
┌──────────────────┐               ┌──────────────────┐
│ User clicks      │               │                  │
│ Submit Button    │               │                  │
└──────────────────┘               └──────────────────┘
        │
        │ Collect nodes & edges from store
        ↓
┌──────────────────────────────────────────────────────┐
│ Prepare JSON Payload                                 │
│ {                                                    │
│   "nodes": [                                         │
│     {"id":"input-1", "type":"customInput", ...},     │
│     {"id":"text-1", "type":"text", ...},             │
│     {"id":"output-1", "type":"customOutput", ...}    │
│   ],                                                 │
│   "edges": [                                         │
│     {"source":"input-1", "target":"text-1", ...},    │
│     {"source":"text-1", "target":"output-1", ...}    │
│   ]                                                  │
│ }                                                    │
└──────────────────────────────────────────────────────┘
        │
        │ HTTP POST
        │ http://localhost:8000/pipelines/parse
        ↓
        ●─────────────────────────────────────────────→
                                                  ┌──────────────┐
                                                  │ Parse Request│
                                                  └──────────────┘
                                                         │
                                                         ↓
                                                  ┌─────────────────┐
                                                  │ Validate Models │
                                                  │ (Pydantic)      │
                                                  └─────────────────┘
                                                         │
                                                         ↓
                                                  ┌─────────────────┐
                                                  │ Count Nodes     │
                                                  │ Count Edges     │
                                                  └─────────────────┘
                                                         │
                                                         ↓
                                                  ┌─────────────────┐
                                                  │ Detect Cycles   │
                                                  │ (Kahn's Algo)   │
                                                  └─────────────────┘
                                                         │
                                                         ↓
                                                  ┌────────────────────┐
                                                  │ Response:          │
                                                  │ {                  │
                                                  │   "num_nodes": 3,  │
                                                  │   "num_edges": 2,  │
                                                  │   "is_dag": true   │
                                                  │ }                  │
                                                  └────────────────────┘
        ←─────────────────────────────────────────────────●
        │
        │ JSON Response
        ↓
┌──────────────────────────────────────────────┐
│ Display in Alert                             │
│                                              │
│ ✓ Pipeline Analysis Results                  │
│                                              │
│ Nodes: 3                                     │
│ Edges: 2                                     │
│ Is DAG: Yes ✓                                │
│                                              │
│ Your pipeline is a valid directed acyclic   │
│ graph!                                       │
└──────────────────────────────────────────────┘
```

### DAG Detection Visualization

```
VALID PIPELINE (DAG):
    ┌─────┐
    │ IN  │
    └──┬──┘
       │
       ↓
    ┌──────────┐
    │ PROCESS  │
    └──────┬───┘
           │
           ↓
        ┌──────┐
        │ OUT  │
        └──────┘

Kahn's Algorithm:
1. IN-degree: IN=0, PROCESS=1, OUT=1
2. Queue: [IN]
3. Process IN → PROCESS: IN-degree→0
4. Queue: [PROCESS]
5. Process PROCESS → OUT: OUT in-degree→0
6. Queue: [OUT]
7. Process OUT
8. All 3 nodes processed ✓
   Result: is_dag = true

─────────────────────────────────────────────

INVALID PIPELINE (HAS CYCLE):
    ┌─────┐
    │  A  │
    └──┬──┘
       │  ↓
       │ ┌──────┐
       │ │  B   │
       │ └──────┘
       │  ↓
       │ ┌──────┐
       └→│  C   │
         └──────┘

Kahn's Algorithm:
1. IN-degree: A=1, B=1, C=1
2. Queue: [] (no node with in-degree 0!)
3. Cannot process any node
4. No nodes processed
   Result: is_dag = false
```

---

## UI Layout

### Main Application Layout

```
┌──────────────────────────────────────────────────────────────┐
│  VectorShift Pipeline Builder                                │
│  ┌──────────────────────────────────────────────────────────┤
│  │ [Core]     [Processing]  [Data]                           │
│  │ Input      Text          Validator                        │
│  │ LLM        Filter         Aggregator                       │
│  │ Output     Transform      Splitter                        │
│  └──────────────────────────────────────────────────────────┘
├──────────────────────────────────────────────────────────────┤
│                                                               │
│                    Canvas Area (70vh)                        │
│            [Drag & Drop Nodes Here]                         │
│                                                               │
│                ┌────────────┐                               │
│                │ Input Node │                               │
│                └──────┬─────┘                               │
│                       │                                     │
│                       ↓                                     │
│                ┌────────────┐                               │
│                │ Text Node  │                               │
│                └──────┬─────┘                               │
│                       │                                     │
│                       ↓                                     │
│                ┌────────────┐                               │
│                │Output Node │                               │
│                └────────────┘                               │
│                                                               │
│              [Zoom Controls] [Mini Map]                      │
│                                                               │
├──────────────────────────────────────────────────────────────┤
│                [Submit Pipeline]                             │
└──────────────────────────────────────────────────────────────┘
```

---

## Summary: What Each Part Accomplishes

```
PART 1: ABSTRACTION
├─ BaseNode Component (40 lines)
├─ 4 Refactored Nodes (-40% code)
└─ 5 New Nodes (demonstrated)
   Result: Rapid node creation & maintenance

PART 2: STYLING
├─ Modern Gradient Design
├─ Professional Typography
├─ Smooth Animations
└─ Responsive Layout
   Result: Beautiful, cohesive UI

PART 3: TEXT VARIABLES
├─ Dynamic Sizing Algorithm
├─ Variable Detection (Regex)
├─ Auto Handle Generation
└─ Real-time Updates
   Result: Powerful template system

PART 4: BACKEND
├─ Frontend Integration
├─ REST API Endpoint
├─ DAG Detection (Kahn's)
└─ User Alert Display
   Result: Complete pipeline analysis
```

---

All parts working together create a professional, extensible pipeline builder! 🎉
