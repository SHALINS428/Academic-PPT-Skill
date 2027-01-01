# Changelog

All notable changes to this repository should be documented in this file.

The format is based on Keep a Changelog principles and this repository currently uses a simple manual versioning approach.

## [Unreleased]

- Added an academic writing guide for paper talks and thesis defenses. Shortened both READMEs and illustrated the workflow with a slide from an OTPCL talk.

## [0.3.0]

### Added

- A paper presentation workflow that starts with a reusable written explanation and derives the narrative, evidence and click order from it.
- Six paper presentation guides, including template fallback layouts and a read-only PPTX checker.

### Changed

- One skill selects between paper talks and thesis defenses. The existing defense CLI retains its input and output contract.
- Setup guides describe a single linked installation. Historical slide decks and personal screenshots are unnecessary.

## [0.1.0] - 2026-05-13

### Added

- initial public release of the `academic-ppt` skill
- editable PowerPoint generation workflow based on JavaScript authoring
- source normalization pipeline for `.doc`, `.docx`, `.pdf`, `.md`, `.pptx`, and images
- deck planning workflow for thesis-defense narratives
- validation scripts for render checks, overflow checks, and font checks
- MIT license
- third-party attribution file for upstream open-source references
- repository-level README and contribution guidance

### Notes

- this release focuses on thesis-defense and academic-report scenarios rather than general business slide generation
- the repository includes adapted assets and workflow ideas attributed in `THIRD_PARTY_NOTICES.md`
