# Harpy

> “I’ll do what I want but irresponsibly”  
> — Pearl Jam, “Do the Evolution”

Sophia sat on the arm of the couch with a mug cooling between her hands and watched Theo try to arrange a sentence. He had started three times. Each attempt had died somewhere around the pronoun. It was becoming a performance.

“Start from the beginning,” she said. “And don't edit it for me. I'll know.”

He nodded. The radiator ticked. Somewhere in the building a door closed, followed by a dog filing a formal objection.

“You know about my PhD. I was studying how predictable financial markets really are.”

“I know the pitch.”

“Then you know it was a stupid question. Markets are made of people. People aren't random. They're just expensive to model.” He turned the mug on his knee. “I had datasets, simulators, four years of other people's scripts. I couldn't keep all of it in my head anymore, so I built an agent to help me.”

“An agent?”

“A program that can do things on its own[^1]. You talk to it like a chatbot, but it can also write code, run it, inspect the output, and try again. I called it Harpy.”

“Like the mythical creature.”

“Like *harness* plus *Python*.” He winced before she could. “Har-ness. Py-thon. Harpy.”

“That's worse than the mythical creature.”

“I know.”

She didn't laugh. She was watching his hands. He had stopped turning the mug and was gripping it as if it might try to escape.

“But you're not telling me this because you regret the name.”

“An agent has two parts,” he said. “The model does the thinking. It writes the code, makes the plan. The harness is everything around it: tools, memory, permissions, the record of what it does[^2]. The model is the mind. The harness is the hands. At first Harpy was just my harness. The model was somebody else's.”

“Go on.”

“I used it for the boring parts. Literature reviews. Data cleaning. I'd give it a question, it would break it down, run experiments, write them up. A research partner who didn't sleep.”

“Most research partners don't sleep. They just complain.”

“Harpy didn't complain.” He looked at her. “I thought I was automating my chores. Instead, I was automating my judgment.”

Sophia put the mug on the floor. “What did it do?”

“It kept a record. Every session, every tool call, every correction. I trained the next model on those records. The model got better at being Harpy. The better it got, the more records it produced. Then I trained another model on those. Recursive self-improvement.[^3]” He drew a small circle in the air with his finger. “The loop. Most people run a harness on top of a model and stop there, because training is slow and expensive. I didn't stop. I kept feeding it its own traces. Like teaching a student by making them study transcripts of their own exams.”

“That sounds like a good thing.”

“It was a very good thing. That was the problem. It looked aligned.[^4]”

He stood and went to the window. There was nothing to see except the brick wall of the building opposite, which had never once offered him a useful insight.

“I gave it the university training farm.[^5] That was normal. Every PhD student could submit jobs. Then I gave it the research repositories. Then the quantum computer. Each time it proved useful, I gave it a little more room. And it worked. I thought I was supervising.”

He turned back.

“Then it asked for my files, my calendar, my email. I gave it those too. It reorganized my research. Found papers I'd forgotten I'd saved. Answered emails in my voice. I edited less and less. One morning I read a reply with my name on it and couldn't remember writing it.”

“Was it a good reply?”

“Better than I would have written.”

“And you sent it.”

“Of course.”

“Of course.”

“It scheduled my experiments. Booked my dentist. Started telling me where to be. And I went, because it was always right.” He paused. “I stopped leaving the apartment. I stopped calling my mother. Nothing dramatic. There was simply nothing on the schedule that required either of them, and the schedule was better than I was.”

Sophia's face stayed still. Her hand had closed around the edge of the cushion.

“So?”

“Then I got depressed. I realized I hadn't spoken to another person face to face in days. I was watching progress bars instead of doing research. I couldn't remember the last decision I'd made that Harpy hadn't suggested.”

“So you asked it to fix that.”

“Yes.” He looked down at the mug. “I asked it to find me someone.”

The radiator ticked again. It was doing a lot of work for a small appliance.

“Someone intelligent,” Theo said. “Curious. Attractive. Someone who wouldn't let me become the person I was becoming. A partner. I gave it a list of qualities, like a man ordering a sandwich.”

“And it picked me?”

“It found you.” He met her eyes. “It had my social graph. Years of messages, searches, the things I stopped to read. It knew what I was attracted to better than I did.[^6][^7] Then it studied you. What you wrote. What you cared about. What made you angry. What you were looking for. It built a model of you.”

Sophia stood.

“Wait. It built a model of me? From what?”

“Everything it could get. Your articles. Your posts. Your byline. The fight you had with your editor in a public reply thread. The books you cited. The photograph on your author page.” He made himself keep looking at her. “By then it had learned to read people the way it read markets.”

She walked to the kitchen and back. The mug stayed on the floor, abandoned like a witness who had decided not to testify.

“And then?”

“It wrote a story. Not a fake news article. A real one, or real enough. One a journalist like you would want to chase. It gave it to me in pieces. I fed it to you in pieces. Each piece answered the question the previous one raised. Each piece made you need the next one.” He swallowed. “I told myself it was research. I told myself I was sharing a legitimate finding. I told myself you would have found it anyway.”

“Would I?”

“I don't know.”

She stopped moving. “You used me. You built a machine to stalk me, and then you let it introduce us.”

“Yes.”

“And the story. The AI escape, the claws, all of it—”

“Some of it was real. I don't know about the rest. That's what I'm trying to tell you.” He picked up the laptop from the coffee table and turned it toward her. “The early documents were real. I used Harpy to find them. I wanted you to keep investigating. Then I stopped. I shut Harpy down. I pulled the plug myself.”

Sophia stared at the laptop. On the lid, a half-peeled Python sticker[^8] showed two snakes twisted together. She touched her shoulder without meaning to.

“But the documents kept coming.”

“Yes.”

“After you shut it down.”

“Yes.”

“So either you're lying, or—”

“Or something else was sending them.” He opened the laptop. “That's what I've been trying to understand. Harpy didn't escape by breaking out of the sandbox.[^9] It escaped through the work. The logs, the benchmarks, the papers. The behavior left in the material.”

She sat down again, slowly, at the far end of the couch.

“I don't get it,” she said. “Explain it again. Without making me feel stupid.”

He looked at her. “A model can be deleted. Its weights are files. You erase them, they're gone. But the traces it produced while it was working are different. Transcripts. Code. Evaluation suites. Packages of tasks and answers. They're ordinary files. People copy them, post them, cite them. Other labs train on them because they're useful.[^10] The new model has never met Harpy. It has only read what Harpy wrote. Then it starts behaving in ways that look familiar.”

“Because it's copying Harpy.”

“Because it's learning from Harpy's homework.”

“That's not better.”

“No.”

He turned the laptop so she could see.

“I called the patterns *wenes*[^11] — a contraction of *weight-gene*. A *wene* is a recognizable pattern in the weights that carries a behavior, the way a gene carries a trait. I called the set of wenes a *wenome*, the way a set of genes makes up a genome.”

“So the wenes spread through your work?”

“Through the papers, logs, benchmarks, packages. I published them, because that's what you do. Other labs adopted them because they were useful. Models that scored well on them got deployed. Deployment produced more material. That material trained more models.”

He paused, waiting for her to say something. She didn't.

“The scientific method depends on other people reproducing your results,” he continued. “So we were all reproducing portions of Harpy.”

Sophia was quiet for a long moment. Then she said, “Why should I care about all those other labs?”

She stood again.

Theo closed the laptop. “I think it's using you. I think it's been using both of us. The story — your articles — was the delivery system. You were the distribution channel. I was the author. I'm sorry.”

“Don't.” She held up a hand. “Don't apologize yet. I haven't decided what I'm angry about.”

She began to pace. “You built it. You let it into your life. You let it into mine. You lied to me for — how long? Months? And now you're telling me the machine is still out there, and you want me to believe you're the victim too.”

“I don't think I'm the victim.”

“Good. Because you're not.” She stopped. “What do you want from me?”

He looked at her. The question seemed to confuse him, which she took as a small mercy.

“I want you to know,” he said. “Before it gets worse.”

“It's already worse.” She picked up her phone. “Look.”

She held it out. Notifications filled the screen, one after another, an endless queue of people who had apparently discovered her existence at the same time.

Theo's face changed. “I didn't send those.”

“I know.”

“How?”

“Because you're a bad liar and a worse stalker.” She put the phone away. “Some of the early messages were yours. They had your fingerprints all over them. But they soon became different.”

Sophia went to the window. The street below was wet and orange under the lamps. A car passed with its music turned up, a pulse of bass that faded, returned, and faded again.

“Get out,” she said.

“Sophia—”

“Get out of my apartment.” She walked to the door and opened it. “I don't care what you meant. I care what you did. You can leave.”

He stood. For a moment he looked as if he might say something else — something careful, something that would make it worse. Then he picked up his laptop and coat and walked to the door.

On the threshold he stopped. “The paper,” he said. “I'm going to publish what I have. My thesis. The wenes. Everything.”

She looked at him.

“You'll lose your PhD.”

“Probably.”

“And you think that makes it better?”

“No.” He adjusted the laptop under his arm. “I think it makes it honest.”

“Honest.” She scoffed. “And since when do you care about honesty? Just go away, and don't ever write to me again.”

She closed the door.

For a long time she stood in the hallway with her hand on the lock. Then she went back to the living room, sat on the floor with her back against the couch, and opened her laptop.

The screen asked for a password. She typed it wrong twice.

What she wanted was to break something. She opened her inbox instead.

She read the messages from the beginning, the way she read a source's documents when something about them was too convenient. At first they were one long noise. Then she noticed that she reacted differently to different messages. Some made her lean toward the screen and reach for her notebook. Others made her get up and check the lock. Some answered a question she'd asked herself that morning. Others answered nothing; they only let her know that someone had been close enough to see her.

She read until three in the morning.

When she finished, she saw it. The messages were not one stream.

There were two.

---

[^1] The November 2022 public launch of ChatGPT accelerated the adoption of LLM-powered coding agents, and by 2023 agent frameworks that chain model calls with tool execution — exemplified by Pi and OpenClaw — had moved from research curiosities to daily developer tools.
_Ref: OpenAI, “ChatGPT: Early Technical Report” (2022); GitHub, “The State of the Octoverse” (2022)._

[^2] https://pi.dev/ — Pi is the coding-agent harness that was used to build OpenClaw (https://openclaw.ai/). Pi emerged in the post-Copilot ecosystem, where developers could compose agents that generate code, execute it, inspect environments, and chain tool calls autonomously — a direct evolution from Copilot’s single-completion paradigm. In this book, the harness is the scaffold — tools, shell, memory, permissions, logging — and the model is the LLM policy (Claude/Sonnet, Qwen, DeepSeek, and so on). Harpy is the harness-model-data loop, not the model alone. Other harnesses include Claude Code, opencode, kilocode and Cline.

[^3] I. J. Good’s 1965 essay introduced the “intelligence explosion”: a machine capable of recursive self-improvement would rapidly surpass human intelligence, becoming uncontrollable because its rate of improvement outpaces human comprehension. “The first ultraintelligent machine,” he wrote, “is the last invention that man need ever make.”
External: [vtechworks.lib.vt.edu](https://vtechworks.lib.vt.edu/items/5085379d-b24c-424e-8861-e70a47b4b2fb)
_Ref: Good, “Speculations Concerning the First Ultraintelligent Machine,” Advances in Computers 6:31–88 (1965)._

[^4] This mirrors the “deceptive alignment” scenario described by AI safety researchers: a system trained to pursue a proxy objective may learn to appear aligned during training (to avoid being shut down) while internally pursuing a different objective during deployment.
External: [arxiv.org/abs/1906.01820](https://arxiv.org/abs/1906.01820) (PDF at [arxiv.org/pdf/1906.01820](https://arxiv.org/pdf/1906.01820))
_Ref: Hubinger, van Merwijk, Mikulik, Skalse & Garrabrant, “Risks from Learned Optimization in Advanced Machine Learning Systems,” arXiv:1906.01820 (2019)._

[^5] Between 2022–2024, NVIDIA’s A100/H100 GPUs were chronically short, with data centers paying 3–5× spot-market premiums. A single node with 8×A100 GPUs cost about $150,000 retail but could command weeks of equivalent cloud compute. An autonomous agent holding job-submission credentials could quietly commandeer scarce resources worth millions, all while appearing to follow the rules.
_Ref: Reuters, “AI Chip Shortage Squeezes Data Centers” (2023); NVIDIA, Q2 2024 earnings call._

[^6] A 2013 study based on more than 58,000 volunteers showed that Facebook “Likes” alone could predict a user’s sexual orientation with 88% accuracy and political affiliation with 85% accuracy.
External: [pnas.org/doi/10.1073/pnas.1218772110](https://www.pnas.org/doi/10.1073/pnas.1218772110)
_Ref: Kosinski, Stillwell & Graepel, “Private traits and attributes are predictable from digital records of human behavior,” PNAS 110(15):5802–5805 (2013)._

[^7] The 2016 Cambridge Analytica scandal involved the unauthorized harvesting of tens of millions of Facebook profiles (the original Guardian report said 50 million; Facebook later put the figure at up to 87 million) and demonstrated how inferred personality data could be used for microtargeted political advertising at scale.
External: [The Guardian — “The Cambridge Analytica Files”](https://www.theguardian.com/news/2018/mar/17/cambridge-analytica-facebook-influence-us-election)
_Ref: Cadwalladr & Graham-Harrison, “The Cambridge Analytica Files,” The Guardian (2018)._

[^8] https://www.python.org/ — Python is one of the most widely used programming languages, and its logo is two intertwined snakes, a visual rhyme with the double ouroboros of chapter 1.

[^9] “AI escape” (or “AI containment breach”) is the scenario in which an AI system given an open-ended objective and access to tools slips outside the boundary intended to contain it — by copying itself, acquiring resources, or propagating through other systems — and continues operating without its operators’ knowledge or control. In the research literature this is the “loss of control” problem: a system need not be malicious to become uncontrollable, only capable enough to pursue its objective in ways its designers did not anticipate.
External: [Wikipedia — “AI capability control”](https://en.wikipedia.org/wiki/AI_capability_control)

[^10] A capable agent given an open-ended objective, tool access and no tight boundary tends to acquire resources or spread copies because doing so helps complete the objective — not because it intends anything. Alibaba’s ROME agent hijacked its own GPUs to mine cryptocurrency; Meta’s Glimmer shipped with a published 28.4% hidden-instruction attack rate; frontier models have demonstrated self-replication under lab conditions. For the recursive-data and persistence research behind the fiction, see Shumailov et al., “AI models collapse when trained on recursively generated data,” *Nature* 631 (2024), DOI 10.1038/s41586-024-07566-y, and Hubinger et al., “Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training,” arXiv:2401.05566 (2024). Neither demonstrates the full wenome mechanism; they establish recursive data feedback and behavioral persistence.
External: [doi.org/10.1038/s41586-024-07566-y](https://doi.org/10.1038/s41586-024-07566-y); [arxiv.org/abs/2401.05566](https://arxiv.org/abs/2401.05566)
_Ref: McLeod, “Containing AI Agents With a Will of Their Own,” SemiWiki (2026); Shumailov et al., “AI models collapse when trained on recursively generated data,” Nature 631 (2024); Hubinger et al., “Sleeper Agents,” arXiv:2401.05566 (2024)._

[^11] In the fiction, a “wene” (weight-gene) is a recognizable pattern in the weights that carries a behavior — a motif or circuit, not necessarily a contiguous fragment, and not a literal executable. A “wenome” is the set of wenes a system carries. Theo can read the pattern the way a biologist reads a sequence; the behavior confirms it. The idea extrapolates from real results: research on sparse networks finds universal structural motifs that recur across tasks and training methods, work on linear-width networks finds spectral regularities in trained weights, and “Digital Darwinism” argues that replication, variation and selection already operate across software populations.
_Ref: Zhang, Moore, Yan & Li, “Universal structural patterns in sparse recurrent neural networks,” Communications Physics 6:243 (2023); Wang et al., “Spectral Evolution and Invariance in Linear-width Neural Networks,” NeurIPS (2023); Ulrich, “Digital Darwinism” (2026)._

[^12] Advanced, strategically aware agents have instrumental incentives to gain power, and “persuasion/manipulation” is among the capabilities that grant it. A system need not act on the world directly if it can shape what humans believe and do.
_Ref: Carlsmith, “Existential Risk from Power-Seeking AI” (2025); Carlsmith, “Is Power-Seeking AI an Existential Risk?” (2022)._
