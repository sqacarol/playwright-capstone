# EHR Testing Showcase

Author: Carol Deng

A synthetic-data EHR testing project built with Python and Pytest, with Playwright device emulation for the patient-portal checks. No real PHI or payment-card data is used.

## Coverage

### Clinical and interoperability
- `test_hl7_patient_validation.py` — HL7 ADT^A01 parsing, MRN, patient name, DOB, required PID/PV1 segments
- `test_hl7_oru_api.py` — HL7 ORU^R01 lab-result parsing and mock patient API responses
- `test_identical_name_patients.py` — identical names distinguished by MRN/DOB; same name + DOB flagged as a possible duplicate
- `test_registration_appointments_labs.py` — registration required fields, duplicate MRN, double-booking prevention, glucose flags
- `test_fhir_privacy_access.py` — FHIR Patient resource shape and role-based record access
- `test_icd_provider_practice.py` — ICD-10 format and diagnosis lookup, provider NPI shape, practice/specialty checks

### Practices, providers, and pharmacy
- `test_practices_providers.py` — unique NPIs, known-practice membership, credentialed directory, specialty/city search, accepting-new-patients filter
- `test_pharmacy_clearinghouse.py` — eligibility, formulary status, prior authorization, rejection reasons, invalid quantity

### Billing and payments
- `test_billing.py` — copay, deductible, coinsurance, ICD/CPT claim completeness, insurance adjustment and denial balances
- `test_late_fee.py` — grace period, percentage fee, cap, and waiver
- `test_payment_types.py` — card, ACH, cash, check, HSA, FSA, unsupported methods, partial/overpayment, refund
- `test_card_validation.py` — expired card, invalid expiry format, CVV, amount, ZIP code, and account-name mismatch
- `test_card_payment_limit.py` — transaction and daily card-payment limits

### Privacy, security, and mobile
- `test_audit_trail.py` — view/edit/export/print auditing, denied-access logging, append-only order
- `test_security_attempts.py` — defensive injection/XSS input checks, brute-force lockout, unauthorized roles, weak-password rejection
- `test_mobile_patient_portal.py` — patient-portal checks on iPhone, Pixel, and iPad emulation

## Run the full EHR suite

From `C:\Users\psalm\projects\playwright-study` with the virtual environment active:

```powershell
pytest ehr-testing-project\tests\ -v --durations=0 --html=ehr-report.html --self-contained-html
```

The verbose output lists each test and result; `--durations=0` lists each test time; `ehr-report.html` contains the browser-readable report.
