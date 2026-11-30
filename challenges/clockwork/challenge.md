# Clockwork

**Category:** Misc / Scripting  
**Difficulty:** Medium  
**Points:** 300  
**File:** `clockwork.json`

A monitoring service exported its event history as JSON. Events arrived from several machines whose clocks were not synchronized. The records include both a local timestamp and a measured clock offset.

**Intended solve:** Normalize each event timestamp by subtracting its `clock_offset_ms`, sort the corrected events chronologically, and concatenate the `fragment` fields in that order.

**Tools:** jq or any programming language.
