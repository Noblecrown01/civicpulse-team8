# Decision log

Each decision has a reason and a status. "To confirm" means the client has not yet agreed.

## 14 Dec 2026

1. **Raw client files stay outside the repository.** They contain names and phone numbers, and the project rules say these must never reach the repository. Status: decided.
2. **Raw files are read by code only, as text first, and never opened in Excel or edited.** Excel can silently change dates and codes, and business rule 10 says nothing in the raw files is changed. Status: decided.
3. **All measures live in `measures.py`, and each is defined once.** The waiting-time calculation sits in one helper, `_hours_to_close` (BRD R10). Status: decided.
4. **Time to close is closed time minus logged time, in hours, with the clock running 24 hours a day** (business rule 2). Dockets with no closed time are left out of the median, the p90 and the share within the standard. Status: to confirm, because open point 1 asks whether closure time can be trusted as restoration time.
5. **The 90th percentile uses the nearest-rank method**: sort the waiting times and take the first value that has at least 90 percent of the values at or below it. It gives a real observed waiting time instead of an interpolated one. Status: to confirm.
6. **A docket is within the standard when its waiting time is less than or equal to the hours allowed.** The urban or rural limit comes from the client's targets file, and the hours are converted from text to numbers. Status: decided.
7. **Volume counts dockets by the day they were logged, by nature and by subdivision.** "Closed" means the docket has a closed time and "open" is logged minus closed (business rule 1). Status: to confirm.
8. **Open backlog at the end of a day** counts dockets logged before midnight at the end of that day that were not closed before then. Age is the hours from logging to that midnight. Status: to confirm.
9. **The 18 spellings of complaint type map onto the six types in the targets file** (NO SUPPLY, LINE SNAPPED, TRANSFORMER, VOLTAGE, METER, STREET LIGHT). The "No Supply - Area" and "NO SUPPLY (FOC)" spellings are treated as NO SUPPLY because the targets file has no separate rows for them. Status: to confirm for "Supply failure", "Voltage fluctuation", "LOW VOLTAGE" and "METER FAULTY".
10. **Out-of-scope and invalid rows are identified, never dropped silently.** BILLING and NEW CONNECTION are excluded from every measure (business rule 4), TEST rows are not dockets (rule 6), and dockets with no subdivision are reported under "Unallocated" (rule 5). Status: decided in the BRD.
11. **Every measure has a test using a small hand-made table with a known answer.** Tests are run from the repository folder with `.venv\Scripts\python.exe -m pytest`. Status: decided.