# Erune Rulebook Processing Project – AI Playable System

## 🎯 Overall Goal

Transform the raw Erune rulebook into a system that produces:

- A cleaned and structured Markdown manual
- A reconstructed symbol database
- A machine-readable rule system
- A knowledge base usable by an AI agent to simulate gameplay

---

## 🟢 System Status

This document functions as:

- Human execution guide
- AI workflow tracker
- Progress monitoring system

Statuses:

- ❌ Not Started
- 🔄 In Progress
- ✅ Completed

Each phase must define:

- Status
- Artifacts
- Validation
- Completion Criteria

---

# Phase Overview – Model Assignment & Execution Table

This table replaces the simple checklist.

It defines:

- What each phase does
- Which model to use
- What artifacts are produced
- What context the model receives

---

| Phase | Purpose | Primary Model | Fallback Model | Required Artifacts | Model Context (Instruction Given To AI) |
|-------|----------|-------------|--------------|------------------|----------------------------------------|
| Phase 1 – Text Normalization | Clean raw PDF text, remove artifacts, fix page numbers | `deepseek-r1` | `gemma3:27b` | `processed/cleaned.md` | You are cleaning raw PDF text. Remove headers/footers. Fix broken lines. Preserve meaning. Do NOT interpret rules. Output structured text only. |
| Phase 2 – Structural Parsing | Detect sections, headings, tables, metadata | `gemma3:27b` | `deepseek-r1` | `structured_sections.md`, `page_map.json` | You extract structure from cleaned text. Identify headings, sections, tables, page numbers. Add structure without altering meaning. |
| Phase 3 – Symbol Reconstruction | Identify missing symbols and build symbol database | `gemma3:27b` | `deepseek-r1` | `symbol_database.json`, `updated_manual_with_symbols.md` | Infer missing symbols from context. Build symbol registry with page references. If uncertain, mark as "Requires Review". Do not hallucinate meaning. |
| Phase 4 – Rule Formalization | Convert natural rules into structured machine-readable format | `qwen3-coder` | `gemma3:27b` | `structured_rules.json`, `rule_engine.py` | Convert rules into structured JSON with trigger, conditions, and effects. Preserve logic exactly. Output must be valid schema-compliant JSON. |
| Phase 5 – Validation & Simulation | Test structured rules, detect inconsistencies | `deepseek-r1` | `gemma3:27b` | `simulation_tests.py`, `validation_reports/` | Validate consistency between rules, symbols, and structure. Detect contradictions and missing references. Output error reports or confirmations. |
| Phase 6 – AI Optimization | Optimize indexing & retrieval for AI querying | Lightweight automation + Large model for refinement | `deepseek-r1` | `final/ai_ready_manual.md`, indexed database | Improve searchability and retrieval efficiency. Suggest improvements to structure for better AI querying. |


---

# Phase 1 – Text Normalization & Raw Cleanup

## Status
❌ Not Started

## Goal

Convert raw PDF text into clean structured base content.

## Tasks

- Extract raw text using:
  - PyMuPDF
  - PDFPlumber

- Remove:
  - Page headers
  - Page footers
  - Repeated page numbers
  - Duplicate titles

### Fix Embedded Page Numbers

Example:

2The Combat Flow

Convert to:

Page: 2  
Title: The Combat Flow  

Use regex to separate numbers from text.

---

### Normalize

- Fix broken paragraphs
- Normalize spacing
- Remove artifact characters

---

## Artifacts

- raw_text.txt
- processed/cleaned.md

---

## Validation

Phase is complete when:

- Headers removed
- Page numbers extracted
- Clean Markdown file created

---

# Phase 2 – Structural Parsing

## Status
❌ Not Started

## Goal

Extract structural meaning from cleaned text.

---

## Tasks

### 2.1 Page Number Extraction

Detect:

- Numbers attached to headings
- Numbers at line starts
- Embedded page markers

Convert to metadata:

{
  "page": 12,
  "section": "Combat Flow"
}

---

### 2.2 Section & Rule Detection

Identify:

- Main sections
- Subsections
- Definitions
- Rule blocks
- Examples
- Exceptions

Convert into structured Markdown:

## Section Name

### Subsection

Rule text...

---

### 2.3 Table Extraction

If tables exist:

- Convert to Markdown tables
- Or convert to structured JSON

Tables must not remain raw text.

---

## Artifacts

- structured_sections.md
- page_map.json

---

## Validation

Phase is complete when:

- All section headings detected
- Page numbers mapped correctly
- Tables converted

---

# Phase 3 – Symbol Reconstruction & Mapping

## Status
❌ Not Started

Symbols are missing and must be reconstructed manually with AI assistance.

---

## Goal

Reconstruct missing symbol definitions and map them to rules.

---

## Tasks

### 3.1 Symbol Discovery

Search for:

- Image placeholders
- Broken references
- Text referencing icons
- Empty image markers

Manually identify missing symbols.

---

### 3.2 Create Symbol Registry

processed/symbol_database.json

Example:

{
  "symbol_id": "shield_sword",
  "visual_description": "Shield crossed with sword",
  "rule_meaning": "Represents attack modifier during combat",
  "page_reference": 45
}

---

### 3.3 Map Symbols in Text

Replace missing symbol references with structured tags:

Instead of:

[image missing]

Replace with:

(Symbol: Shield + Sword → Attack Modifier)

Link symbols directly to rule sections.

---

## Artifacts

- symbol_database.json
- updated_manual_with_symbols.md

---

## Validation

Phase is complete when:

- All symbols accounted for
- Each symbol has defined meaning
- Symbols reference valid pages

---

# Phase 4 – Rule Formalization for AI Execution

## Status
❌ Not Started

---

## Goal

Convert natural language rules into structured machine-readable rules.

---

## Tasks

### 4.1 Identify Game Triggers

Examples:

- Dice roll
- Turn start
- Turn end
- Card draw
- Combat phase
- Resource change

---

### 4.2 Extract Rule Effects

Examples:

- Modify stat
- Gain resource
- Apply condition
- Move token

---

### 4.3 Convert Rules Into Structured Format

processed/structured_rules.json

Example:

{
  "rule_id": "combat_bonus_01",
  "trigger": "dice_roll == 6",
  "conditions": "player.has_symbol(shield_sword)",
  "effect": "player.attack += 2"
}

---

### 4.4 Build Rule Execution Model

Create a rule engine that:

- Reads structured rules
- Evaluates triggers
- Applies effects
- Updates game state

---

## Artifacts

- structured_rules.json
- rule_engine.py

---

## Validation

Phase is complete when:

- Rules executable
- Rules reference valid symbols
- Simulation can process a turn

---

# Phase 5 – Validation & Simulation Testing

## Status
❌ Not Started

---

## Goal

Verify correctness of structured output.

---

## Tasks

### Manual Validation

Check:

- Page numbers match
- Symbols mapped correctly
- Rules complete
- Sections intact

---

### AI Simulation Testing

Create test scenarios:

- Simulate a full turn
- Simulate combat
- Simulate resource generation

Let AI execute rules.

Compare outputs to expected behavior.

Fix inconsistencies.

---

## Artifacts

- simulation_tests.py
- validation_reports/

---

## Validation

Phase is complete when:

- Simulation runs without crashing
- Rules behave consistently
- Errors minimized

---

# Phase 6 – AI Optimization

## Status
❌ Not Started

---

## Goal

Prepare system for efficient AI querying.

---

## Tasks

### Export Final Artifacts

Generate:

- cleaned_manual.md
- symbol_database.json
- structured_rules.json
- page_map.json

---

### Add Retrieval Layer

Index:

- Structured manual
- Symbols
- Rules

Using embeddings for semantic search.

---

### Enable Intelligent Queries

AI should answer:

- What happens when symbol X appears?
- How does combat resolution work?
- What rules apply in phase Y?

System retrieves structured data before answering.

---

# Final Project Structure

/erune-ai-project  
│  
├── raw/  
│   ├── rulebook.pdf  
│   └── raw_text.txt  
│  
├── processed/  
│   ├── cleaned.md  
│   ├── structured_sections.md  
│   ├── symbol_database.json  
│   ├── structured_rules.json  
│   └── page_map.json  
│  
├── engine/  
│   ├── rule_engine.py  
│   └── simulation_tests.py  
│  
└── final/  
    └── ai_ready_manual.md  

---

## Automated Verification

The system should periodically verify:

- Required files exist
- JSON schemas are valid
- Symbols reference valid pages
- Rules reference valid symbols
- Rules reference valid triggers

If validation fails → mark phase as incomplete.