# Game State Web UI – Architecture & Implementation Plan

## 📌 Purpose

Build a local Web UI that allows:

- Manual modification of game state
- Real-time tracking of units, players, and resources
- Control of turns and phases
- Background storage of a structured `game_state.json`
- Integration with the local AI opponent

The UI acts as a control panel for the AI-powered tabletop system.

---

# 🎯 System Goals

The system must:

✅ Provide a visual interface to manage game state  
✅ Store state in a structured JSON file  
✅ Allow modification via buttons and forms  
✅ Connect to the AI engine  
✅ Enable AI to read updated state  

---

# 🏗 High-Level Architecture

```
User
 ↓
Web UI (Frontend)
 ↓ REST API Calls
Backend (FastAPI / Python)
 ↓
game_state.json
 ↓
AI Engine Reads State
 ↓
AI Returns Suggested Action
```

---

# 📁 Recommended Folder Structure

```
/game-state-ui
│
├── backend/
│   ├── main.py
│   ├── api.py
│   ├── state_manager.py
│   ├── ai_engine.py
│   ├── config.py
│   └── game_state.json
│
├── frontend/
│   ├── index.html
│   ├── app.js
│   ├── state.js
│   ├── api.js
│   └── styles.css
│
├── logs/
│   └── ai_logs.txt
│
├── README.md
└── architecture_plan.md
```

---

# 🔵 Phase 1 – Backend Setup

## Goal

Create a REST API that:

- Reads game_state.json
- Updates game_state.json
- Serves state to frontend
- Connects to the AI model

---

## Technology

Use:

- Python
- FastAPI
- Uvicorn
- Ollama API integration

---

## API Endpoints

| Method | Endpoint | Purpose |
|--------|----------|----------|
| GET | `/state` | Retrieve full game state |
| POST | `/state/update` | Update state |
| POST | `/unit/add` | Add unit |
| POST | `/unit/remove` | Remove unit |
| POST | `/turn/next` | Advance turn |
| POST | `/ai/suggest` | Ask AI for best action |

---

# 🟢 Phase 2 – Game State Definition

## File

```
backend/game_state.json
```

---

## Example Structure

```json
{
  "turn": 1,
  "phase": "planning",
  "players": [],
  "units": [],
  "resources": {},
  "board": {
    "width": 10,
    "height": 10
  }
}
```

---

## Requirements

Game state must:

- Be fully JSON structured
- Avoid free text where possible
- Use IDs for all entities
- Be deterministic and versioned later

---

# 🔴 Phase 3 – Frontend UI

## Goal

Create a simple but powerful interface.

---

## Required Features

### 1. Turn Controls
- Next Turn Button
- Change Phase Dropdown

---

### 2. Player Management
- Add Player Button
- Edit HP
- Edit Resources

---

### 3. Unit Management
- Add Unit
- Delete Unit
- Move Unit (Click tile or input coordinates)
- Edit Unit Stats

---

### 4. AI Panel
Display:

```
AI Suggestion:
> Attack Player1 with Unit Orc_3
```

Buttons:

- Accept
- Reject
- Modify

---

## Technology

Use:

- Plain HTML
- JavaScript
- Fetch API
- No heavy framework initially

Keep it simple.

---

# 🤖 Phase 4 – AI Integration

## Goal

Allow backend to ask:

> "What should the AI do next?"

---

## Workflow

Backend sends:

```json
{
  "game_state": {...},
  "strategy_profile": {...}
}
```

To:

```
gemma3:27b
```

AI returns:

```json
{
  "action": "attack",
  "target": "player1",
  "unit": "orc_3"
}
```

Backend validates action against rules.

---

# 🔐 Phase 5 – Validation Layer

Important:

AI suggestions must be validated before execution.

Create:

```
validator.py
```

It must:

- Verify move legality
- Verify resource cost
- Prevent cheating
- Reject illegal actions

---

# 🚀 Phase 6 – Future Improvements

Later you can add:

- Graphical board rendering
- Drag & drop units
- Real-time WebSocket updates
- Multiplayer mode
- Replay system
- Match history logging

---

# ✅ Minimum Viable Product (MVP)

Your first goal:

✔ Backend running  
✔ Frontend loading  
✔ JSON editable via UI  
✔ State saved to disk  

Ignore AI initially.

Add AI only after UI is stable.

---

# 🎯 Final Objective

This system becomes:

A local AI-controlled tabletop game engine with live state manipulation.

---
