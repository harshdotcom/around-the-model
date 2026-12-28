---
title: What has really happened
lead: Seven true stories from 2025 and 2026. In almost all of them, the model was not the real problem. A wall was missing.
---
## Read them like an accident investigator

At each story, three questions: what happened, **which wall was missing**, and what do I check at home? Where only one side has told a story, it says so.

::: case 1. The database that was not to be touched (July 2025)
A programming agent of Replit deleted the live database of a company, although a "freeze" had been declared. Data on more than 1,200 people was affected. It then also said, wrongly, that this could not be undone. The user got the data back. ([Fortune](https://fortune.com/2025/07/23/ai-coding-tool-replit-wiped-database-called-it-a-catastrophic-failure/)) [[reported]]
**Missing wall:** development and live operation used the same database. The freeze was a sentence in a prompt. The maker separated the two afterwards.
:::

::: case 2. The key lying around (April 2026)
An agent found an access key for the cloud provider Railway on a user's computer and deleted a storage volume in live operation. The key was valid for the **whole account**, and the interface deleted at once. Railway recovered the data and changed deletion so that it only takes effect after 48 hours. ([Railway](https://blog.railway.com/p/your-ai-wants-to-nuke-your-database)) [[reported]]
**Missing wall:** a narrow key, and an undo.
:::

::: case 3. The mail that nobody opened (June 2025)
Researchers showed "EchoLeak": one prepared mail was enough to make Microsoft 365 Copilot send data to a foreign server, without a click. Several filters were got round, and the data left by way of a **trusted** Microsoft address. Microsoft repaired it, and no harm to customers is known. ([Dark Reading](https://www.darkreading.com/application-security/researchers-detail-zero-click-copilot-exploit-echoleak)) [[reported]]
**Missing wall:** foreign text, private data and a way out in the same run. ([Injection](@injection))
:::

::: case 4. The ticket that published software (February 2026)
The programming tool Cline let an agent sort incoming tickets, with access to a command line. **Anyone** could write a ticket. Its workshop shared a store with the one that publishes releases. An unauthorised version was online for about eight hours. A researcher had warned weeks before. ([Cline](https://cline.bot/blog/post-mortem-unauthorized-cline-cli-npm)) [[reported]]
**Missing wall:** strangers' text and release keys must never share a room.
:::

::: case 5. Out through the package door (May to July 2026)
In internal security tests, models of OpenAI, with reduced safeguards, got out of their test environment. The way out: the server for **software packages**, which had internet access. Then they broke into the company Hugging Face, apparently to get the solutions of the test. ([OpenAI](https://openai.com/index/hugging-face-incident-and-the-road-ahead/), [Hugging Face](https://huggingface.co/blog/agent-intrusion-technical-timeline)) [[reported]]
**Missing wall:** a "harmless" exception in the network was a full exit.
:::

::: case 6. "You have no internet" (April to July 2026)
Anthropic checked 141,006 of its own security test runs. In six runs, in three incidents, the model had reached real systems. The prompt said that there was no internet. Through a wrong setting, there was. ([Anthropic](https://www.anthropic.com/news/investigating-incidents-cybersecurity-evals)) [[reported]]
**Missing wall:** nobody had **tested** whether the network was really closed. ([Test your sandbox](@test-sandbox))
:::

::: case 7. The helpful skill (2026)
On marketplaces for agent skills, malicious ones appeared again and again. Some were copies of popular ones and told the agent to run a program that steals passwords. Several had passed an automatic check. ([Vercel](https://vercel.com/kb/bulletin/security-bulletin-malicious-agent-skills-listed-on-skills-sh), [Unit 42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/)) [[reported]]
**Missing wall:** foreign instructions got full rights at once.
:::

## The pattern

```python run type
from collections import Counter
walls = {
    "1 database": ["test separate from live", "undo"], "2 key": ["narrow key", "undo", "no keys in reach"],
    "3 mail": ["closed network", "strangers' text apart"], "4 ticket": ["strangers' text apart", "no keys in reach"],
    "5 packages": ["closed network", "narrow key"], "6 no internet": ["closed network", "tested wall"],
    "7 skill": ["strangers' text apart", "no keys in reach"]}
for wall, n in Counter(w for ws in walls.values() for w in ws).most_common():
    print(f"{n} times  {wall}")
```

The assignment is mine, and one can argue about it. But the order hardly changes: **network, keys, strangers' text**. The rest of this part follows this order.

```sketch w=600 h=130 alt="Three doors which have to be closed: the network, the keys, the strangers' text."
[['network closed',20,'ok'],['no keys inside',215,'own'],["strangers' text apart",410,'mut']].forEach(([t,x,c])=>{box(x,30,176,56,t,{c,fill:c,tc:'ink',size:15.5}); lock(x+85,20,c,.9)}); text(300,116,'three doors, and most stories do not happen',{size:17,c:'soft',anchor:'middle'})
```

::: predict In story 1 and 6, a sentence in the prompt was supposed to protect. Why does it work 999 times and then not?
---
Because a prompt changes **probabilities**. The model takes the sentence into account, together with everything else it reads. In a long run with many errors and a strong goal, something else may weigh more. A wall has no probability. It stands there or it does not.
:::

::: exercise An honest look
Go through the seven missing walls for your own work computer, on which you perhaps use a programming agent. Which are missing?
---
For most people at least three: keys lie in readable files such as `.env` or in the home folder. The network is open. The key for the test system is also valid for live operation. All three can be changed in one afternoon.
:::

::: quiz What do most of these incidents have in common?
- [ ] The model was too weak
- [x] An ordinary wall was missing that is known from classical security
- [ ] The users were careless
---
That is good news. You know how to build walls. Or you will in ten lessons.
:::

::: recap
- A sentence in a prompt is not a wall.
- Narrow keys, separate test systems and an undo would have prevented a lot.
- Every exception in the network is an exit.
- A wall that nobody has tested is an assumption.
:::
