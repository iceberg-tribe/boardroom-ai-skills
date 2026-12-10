# Worked Example: Vendor Pitch Downgraded at Layer 3

**User Input:** "A vendor pitched an autonomous AP Invoice Agent. When a PDF invoice arrives by email, it reads the PDF, checks the PO number in NetSuite, matches line items, and routes mismatches to finance."

---

### Verdict
**Single API Call (Paired with Plain Code)**
The workflow follows the same steps in the same order every time; it needs structured PDF extraction, not runtime planning or autonomous branching.

### Simplest Viable Alternative (Forced Downgrade)
- **Design:** Use a single LLM API call (or OCR/extraction endpoint) with strict JSON schema validation to parse the PDF into vendor, PO number, and line items. Pass that JSON to plain code that queries NetSuite, runs exact tolerance checks, and routes exceptions to Finance.
- **Where it breaks:** Nothing material breaks—build this instead.

### Risk & Ownership Check
- **Cost of error:** Misread line items or amounts could trigger overpayments; mitigated by deterministic 3-way match tolerances and mandatory human approval above threshold.
- **Exception owner:** Accounts Payable Manager (owns mismatch queue and vendor follow-ups).

### Next Step
Route to internal finance engineering or ERP ops to build a deterministic extraction + matching pipeline. Do not issue an agent RFP or pay per-seat agent platform fees.
