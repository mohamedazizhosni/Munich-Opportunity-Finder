# Where would the intern actually work?

Research proposal · 27 December 2026 · no runtime configuration change.

Start with an explicit **workplace allowlist**. A city label is understandable,
works with sparse postings and avoids claiming that a circular radius represents
public transport. Treat the following as draft settings for review.

```yaml
country: DE
region: Bayern
core: [München]
nearby:
  - Garching bei München
  - Unterföhring
  - Ismaning
  - Ottobrunn
  - Taufkirchen (Landkreis München)
  - Unterschleißheim
  - Planegg
  - Freising
  - Hallbergmoos
  - Aschheim
  - Neubiberg
  - Unterhaching
  - Pullach im Isartal
  - Gilching
  - Weßling
  - Germering
  - Gräfelfing
  - Haar
  - Feldkirchen (Landkreis München)
  - Oberschleißheim
  - Gauting
  - Dachau
  - Karlsfeld
  - Erding
  - Fürstenfeldbruck
  - Höhenkirchen-Siegertsbrunn
  - Poing
  - Vaterstetten
  - Brunnthal
  - Grasbrunn
  - Putzbrunn
  - Kirchheim bei München
  - Eching (Landkreis Freising)
  - Neufahrn bei Freising
  - Holzkirchen (Landkreis Miesbach)
outside_list: review
remote_only: separate
hybrid: require_named_workplace
optional_commute_minutes: null
```

- Preserve the original text. Match case, whitespace and common transliterations
  such as München, Munich and Muenchen. Look up aliases before looking for
  substrings. **Garching bei München is not the city of Munich**. Do not fold
  Garching an der Alz into this search.
- Keep locality and municipality in distinct fields. Index Martinsried under
  Planegg, Parsdorf under Vaterstetten, Stockdorf under Gauting and Oberpfaffenhofen under Weßling after
  checking the site address. A campus spanning adjacent towns, a postal label
  such as Munich Airport or a listing saying only Greater Munich goes to
  review. Confirm the district of ambiguous Taufkirchen, Eching and Feldkirchen.
- For each potential match, retain company HQ, confirmed office and posting
  workplace separately. Accept an office only from a named employer location,
  explicit local team or a role expressly based there. Record the evidence
  date and URL. A local office alone cannot qualify a particular vacancy.
- A posting naming several cities qualifies only if the local office is an
  actual choice for this internship. Remote Germany stays separate. Do not
  infer a workplace from a recruiter address, a fund's office or a customer
  project. Never store a student's home address in this registry.
- For later expansion, use a configurable public departure station and
  one-way transit threshold agreed with the student. Compare a weekday arrival
  and return journey before expanding the list. Until then no travel-time or
  radius promise is made. Boundary edits should trigger a fresh review of
  pending sites, not a rewrite of the original evidence.

**Review examples** · A Munich HQ plus a Berlin-only internship fails the local
role check. A foreign HQ plus a confirmed Ismaning internship passes. A role
labelled Martinsried can pass after checking Planegg. A German remote role
needs a separate preference decision.
