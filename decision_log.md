# Decision log

Each decision has a reason and a status. "Confirmed by client" means the client agreed in the project's client messages, and his answers are part of the requirements (BRD section 13). "To confirm" means he has not answered yet.

## Data handling

1. **Raw client files stay outside the repository.** They contain names and phone numbers, and the project rules say these must never reach the repository. Status: decided.
2. **Raw files are read by code only, as text first, and never opened in Excel or edited.** Excel can silently change dates and codes, and business rule 10 says nothing in the raw files is changed. Status: decided.
3. **The 18 spellings of complaint type map onto the six types in the targets file.** NO SUPPLY: NO SUPPLY, No Supply, No Supply - Area, NO SUPPLY (FOC), Supply failure. VOLTAGE: VOLTAGE, Voltage, Voltage fluctuation, LOW VOLTAGE. METER: METER, Meter, METER FAULTY. TRANSFORMER, LINE SNAPPED and STREET LIGHT stay as they are. **Any spelling that is not on this list is set aside for review with a reason code and never guessed into a category.** Status: confirmed by client, 14 Dec (the four less obvious spellings were asked about directly).
4. **Out-of-scope and invalid rows are identified, never dropped silently.** BILLING and NEW CONNECTION are excluded from every measure (business rule 4), TEST rows are not dockets (rule 6), and dockets with no subdivision are reported under "Unallocated" (rule 5). Status: decided in the BRD.
5. **Urban or rural.** Agricultural (AG) consumers are rural whatever their subdivision, and Hingna, Kamptee and Butibori are rural. Status: confirmed by client, 14 Dec. To confirm: that every other subdivision is urban.
6. **Storm days.** A docket belongs to a storm day by the date it was logged, for the whole calendar day. A docket raised during a planned shutdown does not count against the standard; if it also falls on a storm day, it is reported under planned shutdown, not storm, so the storm figures show only storm-day complaints that are not planned shutdowns. For the statement both ways, the monsoon months are June to September. Status: confirmed by client, 14 Dec. The client still has to send the four storm dates and the subdivisions covered.
7. **Batch-closed dockets.** Closure time is not trusted for no-supply dockets, because clerks close dockets in batches at 8 am, 4 pm and midnight. Dockets closed exactly at one of those times are flagged, and the within-standard share is reported both with and without them. Status: confirmed by client, 14 Dec. To confirm: whether the flag applies to no-supply dockets only or to all complaint types.

## Measures

8. **All measures live in `measures.py`, and each is defined once.** The waiting-time calculation sits in one helper, `_hours_to_close` (BRD R10). Status: decided.
9. **Time to close is closed time minus logged time, in hours, with the clock running 24 hours a day** (business rule 2). Dockets with no closed time are left out of the median, the p90 and the share within the standard. Status: confirmed by client, 14 Dec, with the batch-closing change in decision 7.
10. **The 90th percentile uses the nearest-rank method**: sort the waiting times and take the first value that has at least 90 percent of the values at or below it. Status: confirmed by client, 14 Dec.
11. **A docket is within the standard when its waiting time is less than or equal to the hours allowed.** The urban or rural limit comes from the client's targets file, and the hours are converted from text to numbers. Status: confirmed by client, 14 Dec.
12. **Volume counts dockets by the day they were logged, by nature and by subdivision.** "Closed" means the docket has a closed time and "open" is logged minus closed (business rule 1). Status: confirmed by client, 14 Dec (his reply was partly cut off after "Volume by the day logged").
13. **Open backlog at the end of a day** counts dockets logged before midnight at the end of that day that were not closed before then. Age is the hours from logging to that midnight. Status: confirmed by client, 14 Dec.
14. **Every measure has a test using a small hand-made table with a known answer.** Tests are run from the repository folder with `.venv\Scripts\python.exe -m pytest`. Status: decided.
15. **A docket with no subdivision, from a consumer who is not agricultural, is treated as urban for now.** The client's rule says every other subdivision is urban, but does not say what to do when the subdivision is missing. Status: to confirm with client.
16. **A docket with a blank consumer category, in a subdivision other than Hingna, Kamptee or Butibori, is treated as urban for now.** We cannot tell whether the consumer is agricultural. Status: to confirm with client.