# Erune-MOS-AI

An attempt to parse the *Erune* board game rulebook so an AI can interpret it — and act as the **Master of Shadows (MoS)**, a tactical AI opponent for human players.

## 🎯 Goal

Transform the Erune rulebook into a structured, AI-interpretable system. The endgame: an AI that understands the rules, respects their limits, and can run a full game session via a web frontend backed by real-time JSON game-state files.

## 📖 About Erune

**Erune** is a tactical board game by [Arkada Studio](https://arkada.studio/), originally funded on Kickstarter.

| Product | Links |
|---|---|
| **Erune (Core Game)** | [Kickstarter](https://www.kickstarter.com/projects/arkadastudio/erune-by-arkada-studio#) · [BoardGameGeek](https://boardgamegeek.com/boardgame/275777/erune) |
| **Erune: Light & Darkness (Expansion)** | [Kickstarter](https://www.kickstarter.com/projects/arkadastudio/erune-light-and-darkness) · [Gamefound](https://gamefound.com/en/projects/arkada-studio/erunelightanddarkness) · [BoardGameGeek](https://boardgamegeek.com/boardgameexpansion/397007/erune-light-and-darkness) |

**BoardGameGeek** is a key research resource — reviews, fan-made addons, and rules discussions often fill gaps the official rulebook leaves open.

## 🏗️ System Architecture

### 1. The Rule Engine (Strict Logic)
*   **Format:** JSON/YAML files defining mechanics (Combat, Movement, Resources).
*   **Purpose:** Provides the "hard constraints" the AI must follow.
*   **Location:** `erune-rulebook-project/src/rules/`

### 2. The Symbol Dictionary (Multimodal Bridge)
*   **Purpose:** Connects visual icons (images) to their mechanical definitions.
*   **Structure:**
    ```json
    {
      "symbol_id": "icon_attack_01",
      "image_path": "assets/icons/sword.png",
      "visual_description": "Red sword pointing down",
      "rule_definition": "Deals 1 damage. Costs 1 AP.",
      "errata_note": null
    }
    ```
*   **Workflow:** PDF Extraction → Vision AI Captioning → Human Verification → JSON.

### 3. The MoS Brain (Tactical AI)
*   **Persona:** Strategic, ruthless, but fair.
*   **Memory:** Uses a "Replay Database" (JSON logs of past games) to learn player tendencies and refine strategy.
*   **Ambiguity Protocol:** If rule lookup fails, it pauses and asks the human for clarification.

## 📋 Current Status & Roadmap

### Phase 1: Extraction ✅
*   [x] **PDF Parsing:** Extract text from rulebook PDFs.
*   [x] **Symbol Dictionary:** Build the initial JSON schema for icons.
*   [x] **Rulebook Cleanup:** Convert raw PDF text to clean Markdown.

### Phase 2: Rule Structuring
*   [ ] **Combat Rules:** Define combat logic in JSON.
*   [ ] **Movement Rules:** Define movement logic in JSON.
*   [ ] **Resource Rules:** Define Action Point/Energy logic.

### Phase 3: MoS Core
*   [ ] **System Prompt:** Finalize the MoS persona and constraints.
*   [ ] **Replay Analyzer:** Build tool to analyze past game JSONs.
*   [ ] **Ambiguity Handler:** Implement the "Ask Human" logic.

### Phase 4: UI & Backend
*   [ ] **FastAPI Backend:** Connect AI to the game state.
*   [ ] **Frontend:** Display icons (from Symbol Dictionary) and AI text.

## 📂 Key Directories
*   `backend/`: FastAPI server (to be built).
*   `erune-rulebook-project/`: Parsing scripts and rule definitions.
*   `campaigns/`: JSON templates for adventures and game sessions.
*   `game-state-ui/`: Architecture plans for the web frontend.
