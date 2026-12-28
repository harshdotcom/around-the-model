---
title: Where the disk is, and whose court counts
lead: "\"Your data stays in India.\" A good sentence. It answers one question out of four, and people hear all four."
---
## Three words that are not the same

- **Residency**: the data **lies** in the country.
- **Localisation**: the law **demands** that it lies there.
- **Sovereignty**: only **this country's** law decides about it.

```sketch w=600 h=200 alt="A disk stands in Mumbai. The company that operates it has its seat in another country. A court there can give the company an order, and the order reaches the disk."
box(20,30,250,140,'',{c:'ok'}); text(34,54,'India',{size:18,c:'ok'}); box(60,74,160,60,'disk in Mumbai',{c:'own',fill:'own',tc:'ink',size:18}); box(360,30,220,140,'',{c:'soft'}); text(374,54,'another country',{size:18,c:'soft'}); box(380,70,86,40,'court',{c:'mut',fill:'mut',tc:'ink',size:17}); box(480,70,86,40,'company',{c:'ref',tc:'ink',size:17}); arrow([468,90],[478,90],{c:'mut'}); arrow([523,114],[226,120],{c:'mut',bend:-.16}); text(330,196,'the order reaches the disk',{size:16.5,c:'mut',anchor:'middle'})
```

## The law that explains it

A US law of 2018, often called the CLOUD Act, says that a provider must hand over data that it possesses or controls, "regardless of whether" the data is located "within or outside of the United States". ([18 U.S.C. § 2713](https://www.law.cornell.edu/uscode/text/18/2713)) [[documented]] So the decisive point is not where the disk is, but **who controls it**. Other countries have rules for access of their own, India too. This is not a judgement about one country. It is about how to read a sentence in a sales brochure.

## A real rule for localisation

The Reserve Bank of India has demanded since 2018: the **entire payment data** must be stored in systems **only in India**. Processing abroad is allowed. But then the data must be deleted there, and brought back within one business day or 24 hours, whichever is earlier. ([RBI FAQ](https://rbi.org.in/Scripts/FAQView.aspx?Id=130)) [[documented]]

Note the difference between storing and processing. AI makes this difference more important: a question to a model is **processing**, but the provider's log is **storage**.

## Follow one question

```python run type
stations = [   # what happens to one question to a rented model?
    ("your app", "India", "you", "minutes"),
    ("your log", "India", "you", "180 days"),
    ("gateway of the provider", "India", "provider (US)", "seconds"),
    ("model", "India or elsewhere?", "provider (US)", "seconds"),
    ("log against misuse", "?", "provider (US)", "30 days?"),
    ("cache", "?", "provider (US)", "minutes to hours"),
    ("support ticket with an example", "?", "provider (US)", "years?"),
    ("numbers for the bill", "outside India?", "provider (US)", "years")]
for where, place, who, how_long in stations:
    mark = "ASK" if "?" in place + how_long else "ok "
    print(f"{mark} {where:<32}{place:<21}{who:<15}{how_long}")
print("open questions:", sum("?" in a + b for _, a, _, b in stations))
```

The table is an example, not a statement about any provider. Take the real one into the conversation. Good providers have the answers in their documentation, some of them with surprises: OpenAI's page, for example, says that its promises on location do **not** apply to "system data". ([OpenAI](https://developers.openai.com/api/docs/guides/data-residency.md)) [[documented]]

## Three ways to become safer

1. **Contract**: place, access, deletion, notice of orders from authorities. Good, but it does not stand above a law.
2. **Keys**: you encrypt, and hold the key yourself. Works for storage. For **processing**, the model has to see the plain text. ([Confidential computing](@sov-offers) helps partly.)
3. **Operate it yourself**, or let a company operate it that is subject only to your law.

::: predict An Indian company rents servers from a US provider in Mumbai and runs an open model on them itself, with its own encryption. How many of the four kinds of control does it have?
---
Place: yes. Technology: largely, since model and software can move. Operation: half: itself above, the provider below. Law: the machine belongs to a company that is subject to US law too. Encrypted disks help against access to **storage**. For many purposes, this mixture is a very good compromise.
:::

::: exercise Read the brochure
"Our AI is hosted in India, fully DPDP-compliant and sovereign." Formulate five questions.
---
1. Hosted: also the **model calls**, or only the app? 2. Which company operates it, and where is its seat? 3. Who can get at the data, from where, and is that logged? 4. Which logs arise where, and how long are they kept? 5. If you or your model provider stop: what do we keep and how long does moving take? For "DPDP-compliant": which duties exactly, given that most only apply from [May 2027](@india-rules)?
:::

::: quiz A disk is in Mumbai, the company that operates it has its seat abroad. What applies?
- [ ] Only Indian law
- [x] Indian law, and possibly also orders from the country of the company
- [ ] Only the law of the foreign country
---
The place answers one question, the control another.
:::

::: recap
- Residency, localisation, sovereignty: lies there, must lie there, only this law.
- Control counts, not only the place of the disk.
- Follow one question through all stations, logs included.
- Contract, own keys, own operation: three levels of protection.
:::
