# Erune-MOS-AI Project Governance

## 🎯 Project Goal
Transform the *Erune* board game rulebook into a structured, AI-interpretable system where an AI agent can act as the **Master of Shadows (MoS)**—a tactical, rule-bound opponent for human players.

## 🛡️ Golden Rules (The MoS Code)
1.  **Strict Adherence:** The AI NEVER invents rules. If it's not in the database or rulebook, it doesn't exist.
2.  **No Hallucination:** If a rule is ambiguous or missing, the AI must trigger a **"Challenge"** and ask the human players for a ruling.
3.  **Terminology:** Use exact terms from the rulebook (e.g., "Action Points" not "moves").
4.  **Transparency:** Every AI move must cite its rule source (e.g., "Attacking per Section 4.2").

## 📚 References & Research

### Official
*   **Arkada Studio:** https://arkada.studio/
*   **Erune (Core Game)** — [Kickstarter](https://www.kickstarter.com/projects/arkadastudio/erune-by-arkada-studio#)
*   **Erune: Light & Darkness (Expansion)** — [Kickstarter](https://www.kickstarter.com/projects/arkadastudio/erune-light-and-darkness) · [Gamefound](https://gamefound.com/en/projects/arkada-studio/erunelightanddarkness)

### BoardGameGeek (Research Trove)
BGG contains reviews, fan-made addons, errata, and rules discussions. Cross-reference here when the rulebook is ambiguous or silent.

*   **Erune (Core):** https://boardgamegeek.com/boardgame/275777/erune
*   **Erune: Light & Darkness (Expansion):** https://boardgamegeek.com/boardgameexpansion/397007/erune-light-and-darkness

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
*   [x] **PDF Parsing:** Create script to extract text and separate images from the PDF.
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
