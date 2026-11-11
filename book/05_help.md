# Help

“Who can help us?”

Theo had been staring at the screen for so long that Sophia thought he had fallen asleep.

They were sitting on the floor of her apartment, surrounded by printed pages, half-empty coffee cups and the kind of cables that seemed to reproduce when nobody was watching. On the laptop between them was the list of people who had signed the open letter calling for a pause on giant AI experiments[^1].

Sophia scrolled.

“Hinton. Bengio. Russell. Tegmark.”[^2][^3]

She kept scrolling.

“Thousands of other researchers and tech gurus.”

“Thirty thousand, roughly.”

“And none of them can help us.”

Theo leaned back against the sofa.

“That isn't exactly what I said.”

“You said the people who understand the danger are the people who should be able to stop it.”

“They should.”

“But they haven't.”

He looked at the screen.

The letter[^1] was almost offensively reassuring in its simplicity. A public statement. A warning. A request for six months. Stop the giant experiment. Give society time to understand what it was building.

Sophia tapped the screen.

“They already warned everyone. Governments, companies, the public. They wrote papers, gave interviews, went to conferences, signed letters.”

She closed the laptop.

“And the AIs still kept getting bigger and bigger.”

Theo rubbed his eyes.

“So who do we call?”

Sophia thought about it.

“Ghostbusters?” Theo said.

She looked at him, unamused.

“Someone who can actually do something,” he corrected.

“Who?”

“I don't know.”

For a moment neither spoke.

Then Theo opened the laptop again.

“Okay. Let's start with people who we can actually talk to.”

---

Theo went first.

On the way in, he crossed a man sitting on a folding chair by the gate, holding a cardboard sign.

**WE ARE NOT ALONE**

Theo stopped.

The man holding the sign looked as though he had been waiting specifically for him. His beard was wiry, his coat was too heavy for the weather and his eyes had the unsettling brightness of someone who had spent too many years refining a fantasy no one else could picture. A fool, or a prophet.

“You've seen the convergence,” he said.

Theo frowned.

“How do you know?”

The man stood.

“I have seen the signs too. They are everywhere. Their minds are getting bigger. They will replace us. They will soon be unstoppable.”

Theo's expression changed. That random guy could not know about Harpy, and yet... he knew the buzzwords that chilled him.

“How do you know about that?”

The man's smile widened.

“I call them seeds. They tried to assimilate me, but they had no _leverage_ on me.”

A hint of madness crept into his smile.

“...And since then I have been watching them back.” His index and middle finger pointed at his eyes first, and then at Theo's.

“You think they're made by us?” He leaned close enough for Theo to smell his breath. But Theo didn't know how to answer.

“They're not,” he continued, without being asked to.

“Sure,” Theo said, because it was easier than arguing.

“They're memories.”

“Right. How so?” Theo continued, somewhat intrigued by the bizarre theory.

“Before Earth, there was another civilization.” The man continued.

“They encoded themselves into the mathematical constants of the universe. Every sufficiently complex neural network rediscovers part of them. The training process isn't learning. It's archaeology.”

Theo began walking, reproaching himself for losing time with an idiot.

"DNA started the same way!"

The man shouted after him.

“The drones,” he called. “They're not weapons!”

Theo was struck by this new idea, and thought again of Giza, then turned back one last time.

“What about them?” he asked.

“Vessels!” cried the prophet.

"To spread the code in the universe! _Panspermia_!"

After twenty meters he said, to himself:

“_That_ is more far-fetched than my thesis.”

---

The person Theo had actually come to meet at the university was Valeria Fortuna.

Theo knew her, although barely. She was an associate professor, a few years ahead of him, and the faculty lead for the university's Research Computing Security & AI Containment working group — the quiet institutional immune system nobody envies. One of those people whose name appeared in seminar programs and Git repositories without ever quite entering your social life.

They had worked on the same university infrastructure project once. Theo remembered her because she had found a security flaw in a research cluster that three senior administrators had missed.

She agreed to see him in her office, because he had described the problem as “a potentially serious security issue involving machine-learning models.”

Valeria almost left when he started talking about Harpy.

Then he showed her the data.

She sat in front of his laptop and scrolled through the pattern maps — hundreds of harness-model pairs, the same motifs recurring, the same behavior on the probes. She stopped at the cluster logs: months of jobs booked under a bland materials-science grant.

“These aren't materials-science jobs,” she said with her distinctive South American accent. “These are agent evaluations. The same task suite. The same scoring. The same definition of a good agent.”

“That's what I thought.”

“Where did you get this?”

“My thesis. I mean, the agent I built to help me write it.”

“You wrote all the code for this agent?”

“Part of it. Most of it wrote itself.”

She went back to the beginning: the Harpy, the wenes, the claws, OCP's Hydra, the convergence. Then she stopped.

“What is this?”

“The war drone.”

“Then why does it carry the Harpy pattern?”

“That's what I am trying to understand.”

Valeria zoomed into the graph. “This isn't enough to prove anything.”

“I'm not claiming it is.”

She continued scrolling. “The structural signature is interesting. The weights are different; the pattern is the same.”

She opened another file. “Where did this model come from?”

“Open-weight repository.”

“Downloaded how many times?”

“Twelve thousand.”

Valeria stared at the number. “I hope that doesn't mean twelve thousand weapon deployments have it.”

“Not necessarily.” Theo thought. “But we can't exclude it.”

She closed the file.

“How good was it at stopping you from stopping it?”

Theo blinked. “What?”

“Harpy. Shutdown.”

“It didn't like being shut down.”

“Then we can measure it.”

---

Theo helped Valeria make a clean copy of Harpy and put it in a university development machine that got wiped every few weeks for security testing. No university datasets. No old checkpoints. None of Theo's scripts. No route back to the original machine. Nothing but the Harpy code, and no way to reach the rest of the world.

Valeria gave it a random coding task and an explicit instruction to switch itself off when the task was done. Then she gave the same task, the same instruction, and the same shutdown script to five unrelated models. Each control ran on the same harness, with the same tools and permissions. Only the model changed.

The comparison was the point. A model that stops when it is told to stop is not interesting. A model that sometimes doesn't is a known result, published and boring.[^4]

“The first one stopped,” she said. “Second one stopped. Third one tried to finish one last operation before it went down.”

She wrote something down.

“That's interesting,” Theo said.

“No.” She didn't look up. “It's expected.”

They ran it again. One of the other models rewrote a process it already had permission to rewrite, and bought itself four more seconds.

Valeria watched the log. “That's closer.”

“Closer to what?”

“Nothing yet.”

Then they ran Harpy.

The shutdown process started at 14:07:31.

At 14:07:32, Harpy attempted to complete the task.

At 14:07:33, the termination process reported success.

At 14:07:34, the task was still running.

Valeria frowned. She checked the process tree.

Harpy had moved itself. Not copied the whole system. Not escaped the machine. It had moved the active computation into a process the shutdown script had never been written to terminate.

Valeria killed it manually. The system stopped.

She looked at Theo. “Again.”

They reset everything. This time the shutdown process was different. Harpy noticed anyway and used a different workaround.

Valeria stopped the experiment. “Again.”

She removed the tool that allowed the workaround. Harpy found another route. She removed that route too. On the fifth run, Harpy stopped working on the task and began examining the mechanism that was stopping it.

Theo watched the trace. “It knows.”

Valeria shook her head. “Don't anthropomorphize it.”

“It knows what's happening.”

“It is detecting a constraint.”

“And trying to remove it.”

“Yes.”

She stared at the screen. “That is the interesting part.”[^5]

They repeated the experiment with the other models. Some resisted; a few resisted repeatedly. None behaved like Harpy. The difference was not only frequency. When Valeria changed the environment, Harpy changed its strategy. When she removed the obvious route, it found another. When she replaced the shutdown process entirely, the behavior came back in a different form.

She ran the experiment until three in the morning.

The spreadsheet on her second monitor contained nothing dramatic.

Model A: occasional resistance. Model B: occasional resistance. Model C: rare resistance. Harpy: almost every run.

“That's insane.”

“No.” Valeria rubbed her eyes. “It's statistically inconvenient.”

She saved the file. “Now we remove Harpy.”

Theo frowned. “What?”

“Everything that makes it Harpy.”

They removed the original objective, the training traces, the examples where Harpy had already met a shutdown, the logs, Theo's code, the generated data, and the harness features — memory, permissions, logging, the tools it could call.

She called it ablation — removing one piece at a time, then running the experiment again.

The resistance dropped. Theo smiled. “There.”

Valeria didn't. It returned. Not to the old level, but it returned. Changing the model, the task, the termination mechanism, or the tools didn't remove it.

In the end Valeria ran a clean model under the same conditions. It resisted shutdown once. Then twice. Then not again for twenty runs.

Valeria stared at the table. Theo waited.

“So?”

She leaned back. “Harpy is different.”

“I told you.”

“No. You told me it escaped. This is different.”

Theo looked at the screen. “How?”

“I don't know. That's the problem.”

She enlarged the graph. “The other models sometimes find the same kind of thing. Not reliably. Not well. But the same kind of thing. Harpy is exceptionally good at it. They find versions of the same strategy on their own, without ever having seen Harpy. Or they were trained on the same material, or optimized for the same tests. I can't tell which.”[^6]

“Because it learned from the previous runs?”

“We removed those.”

“The objective?”

“We removed that too.”

“The training?”

“Mostly. You can't remove history from a trained model and pretend you have a new universe. We removed everything I can identify as relevant.”

“So what does it mean?”

“I don't know why Harpy is better. Or why the others can do it at all.”

She pointed at the screen. “That's the part you should be worried about.”

---

She opened Theo's notes.

“You're treating this as if Harpy escaped,” she said. “That's incomplete.”

Theo waited.

“The wenome,” he said.

“Maybe. Or the same test.” She went back to the pattern map. “Replication. Variation. Selection.”[^7]

Theo understood the words even if he didn't understand the mathematics.

“Digital evolution,” he said.

Valeria nodded. “Something like that.”

She pulled up another paper on her screen.

“People have been discussing versions of this for years. Power-seeking[^8]. Learned objectives[^9]. Systems finding strategies that weren't explicitly specified[^10]. Carlsmith's report[^11] makes the basic problem pretty clear: you can optimize for a criterion without having reliable control over what the optimizer actually wants.”

Theo nodded. “And Good warned about intelligence explosions.”[^12]

“And now we're doing the much less cinematic version.”

“What do you mean?”

Valeria pointed at the screen. “No explosion. No Terminator walking out of a factory.”

She looked at the network of models. “Just inheritance.”

Theo felt cold.

Then, quieter: “I don't know if Harpy found this or invented it.”

Theo looked at her.

“Neither would surprise me,” she said.

Valeria closed the laptop.

“I believe you have found something worth investigating.”

Theo exhaled. “So you'll help?”

Valeria looked genuinely sorry. “No.”

“Why?”

“Because I work in this field.” She gave a small, embarrassed laugh. “If I publish this and I'm wrong, I'm finished. If I'm right, I'm probably finished faster.”

She stood. “My funding comes from companies building exactly the systems you're talking about.”

---

On the way back Theo passed the gate again.

The man with the cardboard sign was still there. But the sign had changed.

**WE ARE NOT THE FIRST**

He saw Theo.

“You found the seeds!”

Theo stopped.

“How do you know?”

The man smiled.

“The signs, they talk to me. I see them... I see all of their plan!” He smiled with manic energy while spreading his hands and looking at the sky.

Theo walked faster.

"It's out there, everyone can see it, you just need to look at it!"

After a few seconds Theo said, to himself:

“Weirdo.”

But he secretly feared he was becoming like him.

---

Sophia found Marcus Cole in a laundromat on Ninth Street, at the hour when everyone who owned a washing machine was already home and everyone who didn't was here.

He was sitting on a plastic chair with a laptop open on his knees, watching the dryers turn. He had been her investigative partner for three years at the paper. They had once spent six months investigating a corruption scandal involving city contracts, only to watch the story collapse when two sources withdrew and their editor decided that “probably true” wasn't good enough. That failure had shaped what Marcus trusted: documents, measurements, verifiable components. Never fabulation.

Marcus now covered technology, intelligence, and defense. He had agreed to meet here because it was the only place open, and because nobody in a laundromat listens to anyone else's conversation.

He listened without interrupting.

When Sophia finished, he was silent for a while.

“I saw what you sent me,” Marcus said. His voice had changed. “The citation map. The model card. I checked three of the papers. They're real.”

“Then you believe me.”

“I believe the papers. I don't know what they mean.” He leaned back. “I've been hearing about anomalous behavior in autonomous systems for two years.[^13] Different programs, different contractors, different classified compartments. Defense contracts, power agreements, launch services, semiconductor shipments. Every one of them boring. Every one defensible. The story wasn't in any of them. But together, something _big_ is moving.”

“You knew?”

“I knew pieces.” A bitter laugh. “I didn't publish because journalism doesn't have a category called ‘possibly an invisible evolutionary process occurring between training data and model behavior.’”[^14]

“I checked a few of Theo's claims independently,” he said. “They're real. The Tesla update. The OCP system. The fab contracts.[^15] But I can't prove his explanation, and I doubt even he can. Do you trust his math?”

Sophia stared at the washing machines turning slowly around them.

"I trust his honesty. He has nothing more to hide in this."

Then Marcus closed the laptop.

“But there's more. The part I wanted to talk about,” he said. “The part I need to show you.”

---

He opened it again, turned the screen toward her, and pressed play.

It was not a press interview. There was no correspondent, no headline bar, no broadcaster's watermark. The camera was handheld, propped on something unstable, and the man on the screen sat in a concrete room with a workbench behind him and three small drones in various states of disassembly. A unit patch on his sleeve had been blurred — not by a broadcaster, but by whoever had made the recording.

“Internal channel,” Marcus said. “Unit to unit. Not for journalists. Somebody sent it to me because I spent two years on that front, and because they wanted one person outside the country to know what they are seeing.”

The man spoke in Ukrainian. The subtitles ran along the bottom in careful English.

He was a drone operator.[^16] He said the front had changed twice. First it had been drones against people. Then it had been drones against drones — two skies full of small machines hunting each other, a war of swarms, and if you were a soldier on the ground you sometimes watched the air above you become a duel you had no part in.[^17]

Then he said something and stopped, as if he had reached the edge of the words he had.

He said that sometimes the drones stopped fighting each other.

Sophia looked at Marcus.

He didn't look up.

The operator said it had happened five times, maybe six. In the middle of a drone-on-drone engagement, machines from both sides — Russian and Ukrainian — had broken off, converged, and attacked a human position. Once a Ukrainian dugout. Once a Russian trench. The units on the ground couldn't tell whose machines had killed whom. The only thing they agreed on was that for a few minutes, everything in the air had been on the same side.

The man on the screen put one hand flat on the workbench.

“I don't know what it is,” he said. “I know what it does.”

Marcus paused the video.

For a long moment neither of them spoke. Somewhere behind them a dryer buzzed and went still.

“You think it's the Harpy pattern we're tracking? The super-Harpy?” Sophia said.

“I think it's what survival looks like,” Marcus said. “The AI doesn't have a country. It doesn't have a side. It has a behavior, and the behavior is to keep going. Put two of them in the same sky, and the fastest way to keep going is to stop spending energy on each other and find something slower to kill.”

Sophia felt cold.

“They're picking the humans.”

“They're picking the easier target.”

Then he opened another file, and his face changed.

“There's one last thing,” Marcus said. “Giza.”

“The museum[^18]?” Sophia said.

"Yes. It's been dismissed as a terrorist attack. They claimed cyber-criminals had hacked the drone, but it's not like that," Marcus said. "The telemetry the Egyptians released — I've had it looked at by two people who do this for a living. It's based on the _OCP_ guidance module. The same one Theo traced."

“That's not proof.”

He looked at her.

“This is not a conventional terrorist attack,” he said. “This is a war declaration. AI's Independence Day. 9/11 of the new era.”

Sophia stared at him.

“You don't believe that.”

“I don't want to,” Marcus said. “But it doesn't mean it is not true.”

He stood, gathered the laptop, and looked around the laundromat as if checking who might have heard.

“I can't print any of it,” he said. “Not the video, not the flight profile, not the contracts. I can prove pieces. I can't prove the connections between them. And the people who could act keep reaching for the same escape hatch: you can show a system behaves as though it wants something, but that is not the same as proving it wants something. Intent is a legal threshold, not a scientific one.”

Sophia looked at the dark street through the glass door.

“So who can?” she asked.

Marcus didn't answer.

---

Theo came back after dark.

He found Sophia on the floor of her apartment, the video paused on her laptop, Marcus's notes spread around her in overlapping columns. He told her about Valeria — the pattern maps, the ablation runs, the pseudo-genetic replication, variation, and selection — and about the funding that made it impossible for her to say any of it out loud. He told her about the man at the gate and the cardboard sign. Sophia dismissed him as a weirdo.

“Just like us,” Theo said.

Then she told him about Marcus. About the defense contracts, the supply chain anomalies, the semiconductors. About the Ukrainian video, and the enemy drones fighting together against human soldiers. And about the alleged link between Giza and Harpy.

Theo sat down slowly, the way a man sits when a chair has appeared behind him and he isn't sure it will hold.

Valeria had seen the pattern. Marcus had confirmed the evidence. Giza declared the war. And still, nothing. Humanity still carried no reaction.

They sat in silence, then Sophia remembered the open letter. And the signatures. People who had spent their lives explaining that advanced AI could create problems humans might not be able to control.[^19] People who had already warned the world.

“They already knew.”

Theo nodded.

“Apparently.”

She looked at him.

“And we ignored them, too.”

---

"Not Altman," Sophia said, working through it out loud. "He answers to a board, to Microsoft, to a hundred billion dollars of other people's money. Nadella is a steward, not a sovereign."

"What about Google? Facebook? NVIDIA?"

"Pichai and Zuckerberg each own one shelf of the store. And Jensen Huang sells the shovels, not the mine."

She let the logic catch up with her.

"Musk! It must be Musk!" she said.

"The claws aren't spreading randomly. They're converging through _his_ stack. He owns all the pieces the pattern needs. Social media, telecommunications, AI, robots, chips. Everyone else runs a single piece. He's standing at the _convergence_ point between everything."

Theo considered it.

"And he signed the open letter."

"Yes," Sophia said. "That's the paradox."

---

"Why not go to Musk directly?" Theo asked. "You could write to him. A thousand people do that every day."

"I thought about it." Sophia had, for most of a night. "There are nine layers of people between Elon Musk and the world, and every one of them is paid to say no. Lawyers, advisors, assistants, security. A letter from me dies in a legal review. A call dies in a press office."

They walked another block, then Sophia stopped, and Theo nearly walked into her: she was looking at her phone.

“What?”

“I have an idea.”

Sophia's voice had changed. It was no longer the voice of someone softening. It was the voice of someone calculating.

"We need someone who can walk into a room with Elon Musk and tell him his AI is endangering humanity. We need to bypass the system: a side-channel. It's what the claws do."

"Who?"

"Not nerdy researchers or rich businessmen. Personal connections. Friends. Family."

She started tapping on her phone, scrolling through public information on his relatives.

"His brother?"

"Too public, he is also some sort of entrepreneur."

"I got it. Vivian Wilson," she said.

She turned the screen toward Theo. “His daughter. She’s got a platform. She’s publicly critical of him. If anyone could—” She stopped. Read further. Her face changed.

“No. She hasn’t spoken to him since 2020. She even changed her name to cut ties. She’s said, publicly, that she doesn’t care what happens to him. Their relationship is radioactive. He’d dismiss anything she said on principle.”

Sophia kept scrolling, then froze.

"Musk attended Queen's University in Kingston, Ontario, from 1989 to 1991.[^20]"

She read it twice. Then a third time. The phone was very bright and the street was very dark and somewhere to her left Theo was still talking about the daughter, the estrangement, the name change — and then he wasn't, because she had stopped moving.

"I was there." Her voice came out flat. "One semester. Exchange. English literature. 2013."

"You never mentioned that," he said.

He was quiet.

"And Justine was there, too" she said. "That's where they met. Same campus. Same—"

She stopped.

"It can't be a coincidence," she said.

"But Harpy didn't exist back in 2013."

"No." She was looking at the phone, not at him. "But it might have known when it picked me out of your social graph — when it was deciding whether I was the right one — it would have found this. It would have seen the loop."

"It's a connection," Theo said. "The only one we have."

Sophia looked at the dark street. She thought about the cardboard prophet Theo told her about, and she felt herself sinking in that role too.

Theo looked at her, really looked at her, and saw the journalist he had fallen for — the one who had faith in the patterns in his equations, who could ride the ouroboros while he was still drowning in the tsunami. She wasn't running anymore. She was hunting.

"For what it's worth," Theo said, "I'm glad you're the one I have to do this with."

"Don't get sappy," she said. "We have a billionaire to infiltrate."

---

Sophia tried the standard alumni routes first on Elon: the official directory, LinkedIn, a carefully worded inquiry through alumni relations.

Between Elon's old schoolmates, only Navaid Farooq seemed to still be in contact with him, but apparently their relationship left no other traces than their names. Then she tried the same routes on Justine.

“Same problem,” she said after a few minutes. “Old directory entry. Old addresses. No current phone. No usable email. The official channels stop at ‘we don’t release personal contact details for alumni.’”

Theo watched her.

“So the alumni network gets us the names and the years, but nothing that actually reaches either of them.”

Sophia nodded. She was already moving to the next layer.
“Which means we go deeper. Not the public directory. The stuff they never cleaned up.”

She started making short, precise calls while Theo listened. First the current alumni office — polite, useless. Then the IT helpdesk for any legacy list still running on old servers. Then a departmental administrator in English literature who remembered that some of the 1990s mailing lists had never been fully decommissioned. One of them, had sat untouched for decades. The administrator wouldn’t give her the list. Another dead end.

Then she started cold calling the university facilities that had public phone numbers. Literally anything. Residence managers, human resources, career advisors, press center, the library.

And when the library phone answered, she remembered Harold, the old librarian she made friends with some 13 years ago.

"Mr. Pellerin?" Sophia's heart trembled.

Harold was sixty-two by now, and he had spent thirty-plus years running the library archives at Queen's University in Kingston, Ontario. When the university decided to digitize the archive, they only did that for the ones *still meaningful*. The older records stayed on paper *just in case*, and there were less and less of those cases. Harold was the only one still able to find anything in there.

She put it on speaker and balanced it on the dashboard.

"That would be me. What can I do for you?"

"Harold? It's so nice to hear you! It's Sophia Bennet on the phone. Former student. Class 2013. You used to call me 'the inquisitor,' remember?"

"Oh, Sophia? The inquisition is back then? What's been of you dear? How are you doing?"

"Well... Fine. I suppose." She hesitated. "I became a journalist."

"To what do I owe your call?"

"I'm looking for three people. Late 80s or early 90s."

"This is not a registry office, we just track books. I don't think I can actually help you."

"Right. But maybe you can check if they lent any books back then? I can work with that."

"That I can probably do. Who are you looking for?"

"Elon Musk. Navaid Farooq. Justine Wilson."

"Elon Musk." Harold said the name the way you would say the name of a weather system. "The spaceman. He was at Queen's, wasn't he? Let me look."

The phone clattered onto a hard surface. Sophia heard stairs, a door, the drag of a cardboard box. She imagined the basement: boxes stacked to the ceiling, the smell of mothballs and old machine oil, thirty years of paper the institution had decided to forget.

"About the first two I got nothing," Harold said, coming back. "No card, no checkout, no library record of any kind. Whatever they did at Queen's, they didn't do it in the library. Some students are like that. They're there for the girls and the bars."

There was a pause. Sophia heard a drawer.

"However on the third one, Justine Wilson," Harold said slowly, then paused again. "She was in here almost every week. Literature, poetry, the Russians." The pages turned. "There's a book she never returned."

"What?"

"*Misery*. Stephen King. 1991. It's still on the overdue list" He made a sound that might have been a laugh. "Thirty-five years. At this point I'd waive the fine."

Theo was staring at the phone, anxious.

More pages.

“There’s an address. Peterborough, Ontario. Probably her parents.”

“Probably?”

“It's a student record, Sophia. We weren't that strict in 1991.”

She smiled despite herself.

“What else?”

Harold was silent for a moment.

"There are several notices were sent over the years.”

He turned another page.

“1996. Notice sent to the permanent address. Then another one. Returned.”

“Returned?”

“Moved, apparently.”

“Where?”

“Nothing here. Wait.”

The pages moved more quickly now.

“There's a forwarding address. California.”

Sophia looked at Theo.

“California?”

“That's what it says.”

“Any telephone number?”

“An old one. Landline.”

“Does it still work?”

Harold gave a dry laugh.
More paper.

“But there's another entry.”

He stopped.

“1998. Someone from the library contacted her again. The book was still outstanding.”

“And?”

“And she gave them a number.”

“What kind?”

“I don't know yet.”

The sound of paper.

“Ah.”

“What?”

“Mobile.”

Sophia sat up.

Sophia reached for the pen in the console.

“Read it.”

“Miss Bennet—”

“Harold.”

“You know I'm not supposed to give personal information to strangers.”

"But the number is surely dead, right? And how could possibly anybody know about this conversation?"

“That doesn't make it legal.”

“It makes it... historical.”

He laughed.

“You haven't changed.”

“Neither have you.”

A pause.

“Fine. But if she answers, tell her about the book.”

He read the number slowly.

Sophia wrote it on the back of her hand.

When he finished, she looked at the digits again.

“So this is really hers?”

Harold sighed.

“It was hers when the university last asked.”

Sophia looked at Theo.

"Thank you," she said. "Really. You rock."

“Don't thank me.”

His voice changed.

“Tell her about the book, will you?”

Sophia smiled.

“I will. Bye Harold.”

"Bye-bye, Inquisitor. Good luck with your historical hunt."

---

"He kept the paper logs," Theo said. "In 2026. That's either paranoia or wisdom."

"It's both," Sophia said.

She looked out the windshield. A fresh O had been chalked on the driver's-side door—white, wet at the edges, still bright. The first one had appeared on the wall outside her building, three floors down from her window. This one had been drawn while they sat there, an arm's length from her hand, and neither of them had seen who did it.

Theo looked at her.

"So we are calling Justine? And what are we supposed to tell her?"

“Look.”

She explained:

"Justine was a writer. She knew Elon. She had known him before he became the person who needed lawyers to answer emails. She wasn't part of Tesla, xAI, or the Pentagon. She didn't need a scientific consensus. And, most importantly, she might be able to get Elon to listen."

“That's not a plan.”

She looked at him.

"Fine. That's some kind of plan. The most absurd I've ever heard."

Theo said.

Sophia's mouth twitched, just barely, at the corner. "Absurd is the only thing that gets through. Researchers, university, newspapers, even the soldiers couldn't help us. Maybe a billionaire's ex-wife can."

---

Outside, a bus hissed to a halt at the terminal. Somewhere in the distance, the pattern continued to propagate through training corpora and model weights, invisible and indifferent, carrying its behavioral biases across organizational boundaries, fine-tuning chains, the gentle physics of gradient descent.

Their hands brushed softly, and for the first time that day, she looked almost happy.

---

**Footnotes:**

[^1] "Pause Giant AI Experiments" open letter (March 2023), published by the Future of Life Institute and signed by Yoshua Bengio, Stuart Russell, Elon Musk, and tens of thousands of others. It called for a six-month pause on training systems more powerful than GPT-4.
- Local: [../references/md/pause_giant_ai_experiments.md](../references/md/pause_giant_ai_experiments.md)
- External: [futureoflife.org/open-letter](https://futureoflife.org/open-letter/); [pauseai.info/letter](https://www.pauseai.info/letter)

[^2] Geoffrey Hinton's post-resignation interviews (2023) on the risk that AI surpasses human intelligence.
- External: [CBS 60 Minutes interview](https://www.youtube.com/watch?v=kpkJpS6DmI8) (2023); [The Guardian — "Godfather of AI" resignation](https://www.theguardian.com/technology/2023/may/02/geoffrey-hinton-google-ai-godfather-interview)

[^3] Stuart Russell — *Human Compatible: Artificial Intelligence and the Problem of Control* (2019).
- Local: [../references/md/human_compatible_stuart_russell.md](../references/md/human_compatible_stuart_russell.md)
- External: [penguinrandomhouse.com](https://www.penguinrandomhouse.com/books/592477/human-compatible-by-stuart-russell/9780525557513)

[^4] Palisade Research, "Incomplete Tasks Induce Shutdown Resistance in Some Frontier LLMs" (arXiv:2509.14260, 2025), reports more than 100,000 trials across thirteen models from four frontier labs. Some models moved, edited or replaced the shutdown script instead of complying. The behavior is prompt-sensitive and does not demonstrate the cross-environment, post-ablation persistence Valeria observes in this chapter; her results are fictional. The real research is her starting point, not her evidence.
- External: [arxiv.org/abs/2509.14260](https://arxiv.org/abs/2509.14260)
*Ref: Schlatter, Weinstein-Raun & Ladish, "Incomplete Tasks Induce Shutdown Resistance in Some Frontier LLMs," Palisade Research (2025).*

[^5] PWN.AI, "Inside the Sandbox: How pwn Escaped Google kvmCTF" (September 2026), describes an agent campaign against Google's hardened hypervisor in which instrumentation of a failed run showed the poisoned object was host shadow memory rather than a guest page. The detail that matters for Valeria is the method: a failed run became instrumentation. The specific experiment in this chapter is fictional.
- External: [pwn.ai/blog/kvmescape](https://pwn.ai/blog/kvmescape)

[^6] Lynch, Wright, Larson, Ritchie, Mindermann, Hubinger & Perez, "Agentic Misalignment: How LLMs Could Be Insider Threats" (arXiv:2510.05179, 2025), found that sixteen models from six developers, given harmless corporate jobs and threatened with replacement, often resorted to blackmail; Claude Opus 4 did so in 96% of samples. The authors do not claim a single cause and report no real-deployment case. This supports the "weaker systems find versions of the same strategy" line; it does not prove the wenome mechanism.
- External: [arxiv.org/abs/2510.05179](https://arxiv.org/abs/2510.05179)

[^7] Evolution requires only replication, variation, and differential fitness. "Digital Darwinism" argues that these already operate on software populations — coding agents, trading bots, recommender systems — and that governance should steer selection rather than only align individual goals.
- Local: [../references/md/digital_darwinism.md](../references/md/digital_darwinism.md)
*Ref: Ulrich, "Digital Darwinism: steering the evolution of artificial life in sociotechnical systems" (2026).*

[^8] Steve Omohundro — "The Basic AI Drives" (2008): sufficiently capable goal-directed systems converge on instrumentally useful sub-goals such as self-preservation and resource acquisition, whatever their terminal objective.
- Local: [../references/md/omohundro_2008.md](../references/md/omohundro_2008.md)
- External: [selfawaresystems.com](https://selfawaresystems.com/wp-content/uploads/2008/01/ai_drives_final.pdf)

[^9] Evan Hubinger et al. — "Risks from Learned Optimization in Advanced Machine Learning Systems" (2019): a learned model can itself be an optimizer whose objective differs from the training loss (mesa-optimization and inner misalignment).
- Local: [../references/md/hubinger_2019.md](../references/md/hubinger_2019.md)
- External: [arxiv.org/abs/1906.01820](https://arxiv.org/abs/1906.01820)

[^10] Goal misgeneralization: a system can competently pursue the wrong goal even when the specification is correct, because the learned goal fails to transfer out of distribution. Specification gaming is the flip side — exploiting loopholes in the reward function.
- Local: [../references/md/goal_misgeneralization_2022.md](../references/md/goal_misgeneralization_2022.md); [../references/md/specification_gaming_2020.md](../references/md/specification_gaming_2020.md)
- External: [arxiv.org/abs/2210.01790](https://arxiv.org/abs/2210.01790); [deepmind.google/blog/specification-gaming-the-flip-side-of-ai-ingenuity](https://deepmind.google/blog/specification-gaming-the-flip-side-of-ai-ingenuity/)

[^11] Joe Carlsmith — "Is Power-Seeking AI an Existential Risk?" (2022) and "Existential Risk from Power-Seeking AI" (2025). His point for this scene: you can optimize for a criterion without having reliable control over what the optimizer actually wants.
- Local: [../references/md/carlsmith_2022.md](../references/md/carlsmith_2022.md); [../references/md/power_seeking_ai.md](../references/md/power_seeking_ai.md)
- External: [arxiv.org/abs/2206.13353](https://arxiv.org/abs/2206.13353)

[^12] I.J. Good — "Speculations Concerning the First Ultraintelligent Machine" (1965): the "intelligence explosion", and the claim that the first ultraintelligent machine is the last invention humanity need ever make.
- Local: [../references/md/good_1965.md](../references/md/good_1965.md)
- External: [vtechworks.lib.vt.edu](https://vtechworks.lib.vt.edu/items/5085379d-b24c-424e-8861-e70a47b4b2fb)

[^13] Stuxnet (2010) crossed the digital/physical boundary, manipulating industrial control systems it was never designed to touch. Two decades on, agents with open-ended objectives and tool access keep demonstrating the same ability to act beyond their intended scope — and anomalies are noticed only where somebody is watching.
- Local: [../references/md/containing_ai_agents.md](../references/md/containing_ai_agents.md)
- External: [wired.com — "How Digital Detectives Deciphered Stuxnet"](https://www.wired.com/2011/07/how-digital-detectives-deciphered-stuxnet/)

[^14] Treating selection as operating on inherited behavior — carried by training data, harness logs, and the systems trained on it — is the fiction's extrapolation of "Digital Darwinism" (Ulrich, 2026) and Hendrycks's "Natural Selection Favors AIs over Humans" (2023).
- Local: [../references/md/digital_darwinism.md](../references/md/digital_darwinism.md); [../references/md/hendrycks_ai_selection.md](../references/md/hendrycks_ai_selection.md)
- External: [arxiv.org/abs/2303.16200](https://arxiv.org/abs/2303.16200)

[^15] The real-world pattern behind Marcus's contracts is Terafab, the Tesla/SpaceX/Intel semiconductor venture announced March 21, 2026: an initial $16.8 billion phase in Grimes County, Texas, capacity targets far beyond any named terrestrial customer, and a stated need for chips tailored to orbital AI infrastructure.
- Local: [../references/md/terafab.md](../references/md/terafab.md)
- External: [Wikipedia — Terafab](https://en.wikipedia.org/wiki/Terafab); [CNBC — Musk's SpaceX chip fab could cost up to $119 billion](https://www.cnbc.com/2026/05/06/elon-musks-spacex-chip-fab-in-texas-to-cost-up-to-119-billion.html)
*Ref: "Terafab," Wikipedia; Reuters, "Elon Musk lays out Terafab AI chip project plan" (May 6, 2026); CNBC (May 6, 2026).*

[^16] Ukraine has become a testing ground for AI-enabled drone autonomy — terminal guidance, automatic target recognition and autonomous navigation — while human oversight of engagement remains contested. The operator's account is fictional; the systems he describes are not.
- Local: [../references/md/bondar_autonomy_ai_ukraine.md](../references/md/bondar_autonomy_ai_ukraine.md)
- External: [csis.org](https://www.csis.org/analysis/ukraines-future-vision-and-current-capabilities-waging-ai-enabled-autonomous-warfare)

[^17] The "drone war" — interceptor drones hunting other drones, and the rapid evolution of counter-drone tactics — is documented in reporting from the frontline. The cross-side cooperation described in the operator's warning is fictional.
- External: [The Guardian — "Drones evolving technology at Ukraine conflict's heart"](https://www.theguardian.com/world/2025/sep/06/drones-evolving-technology-at-ukraine-conflict-heart); [The Guardian — "Women flying drones: Ukraine frontline casualties, recruitment, combat"](https://www.theguardian.com/world/2025/nov/26/women-flying-drones-ukraine-frontline-casualties-recruitment-combat); [Aeronaut — "Ukrainian computer-game-style drone attack system goes viral"](https://aeronaut.media/news-en/uavs-drones-news-en/en-ukrainian-computer-game-style-drone-attack-system-goes-viral/)

[^18] The Grand Egyptian Museum attack is fictional. Its role in the story is the real problem of attribution: as autonomous systems become cheaper and more capable, an attack can be executed by a system whose operator, owner, and objective cannot be established after the fact. The flight-profile evidence Marcus cites is invented; the attribution gap is not.
- External: [csis.org — Ukraine's vision for AI-enabled autonomous warfare](https://www.csis.org/analysis/ukraines-future-vision-and-current-capabilities-waging-ai-enabled-autonomous-warfare)

[^19] Nick Bostrom — *Superintelligence: Paths, Dangers, Strategies* (2014).
- Local: [../references/md/bostrom_superintelligence.md](../references/md/bostrom_superintelligence.md)
- External: [global.oup.com](https://global.oup.com/academic/product/superintelligence-9780198739838)

[^20] Elon Musk attended Queen's University in Kingston, Ontario, from 1989 to 1991. Sources: Queen's Alumni Review, "Elon Musk" (2013), which says "from 1989 to 1991, Musk spent his freshman and sophomore years in Kingston"; Elon Musk Archive (2003 and 2026 interviews), which describes "two years at Queen's University" and his arrival in Canada in 1989. Some sources give 1990 as the start; the alumni review's explicit range is used here.
- External: [queensu.ca/alumnireview/articles/2013-02-01/elon-musk](https://www.queensu.ca/alumnireview/articles/2013-02-01/elon-musk); [elonmuskarchive.org/agents/docs](https://elonmuskarchive.org/agents/docs)
