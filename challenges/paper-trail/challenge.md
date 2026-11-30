# Paper Trail

**Category:** Misc / Forensics  
**Difficulty:** Easy  
**Points:** 150  
**File:** `paper-trail.pdf`

An internal report was exported from a document system. The visible report is routine, but the export process may have preserved more than the author intended.

**Intended solve:** Inspect PDF document information and metadata. The flag is stored in the PDF's standard document metadata field `Subject`.

**Tools:** ExifTool, pdfinfo, or any PDF metadata viewer.
