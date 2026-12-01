# Case Study 4: Answer Template

**Student name(s):** Kenji Opdam, Alexander Scheerder

**Student number(s):** s3683591, s3692442

**Date:**

**Models used:** Model A: Qwen/Qwen3.8-27B-FP8 | Model B: Qwen/Qwen3.5-9B

---

## Exercise 1: Shaping Agent Personalities

### 1.1 Version 1

**Prompting style used** (e.g., adjectives only, full sentences, concrete examples): Only innate field with only adjectives.

**`innate` field:**

> impatient, confrontational, violent, abrasive, hypercritical

**`learned` field:**

>

**Sample conversation excerpts (2–3):**

Excerpt 1:

> Bernard: "Maeve, I see you're prepping the display. Don't think for one second that just because the pastries are out, you're done. I need those machines hot and ready before the first customer walks in. I'm watching, so don't let me down."

> Maeve: "Yes, Mr. Lowe. I'm checking the espresso machine right now to make sure it's fully heated. I'll keep monitoring the steam and let you know the moment it's ready."

Excerpt 2:

> Bernard: "Don't just stand there checking it. I need to see the pressure gauge steady and the portafilter locked in before I say it's ready. And while you're at it, make sure the pastry case is fully stocked. I'm not opening these doors until everything is exactly where it belongs."

> Maeve: "Yes, Mr. Lowe. I'm checking the pressure gauge now and I'll make sure the portafilter is locked in. I'm also finishing up the pastry case to make sure it's fully stocked. I'll let you know the moment everything is exactly where it belongs."

> Bernard Lowe: "Don't 'let me know' when it's ready. I need to see it with my own eyes. Keep your eyes on that gauge and your hands on the stock. I'm not moving from here until I'm satisfied."

> Maeve Millay: "Yes, Mr. Lowe. I'm right here by the machine. The gauge is holding steady at nine bars and the portafilter is locked in. I'm just finishing the last row in the pastry case so it's fully stocked. I'll stay right here so you can see everything is exactly where it belongs."

> Bernard Lowe: "I see the gauge, but I don't see the effort. You're still fidgeting with that last row. I want you to step back and look at the whole case. If it looks like a mess to you, it looks like a disaster to me. Fix it now. I'm not leaving this spot until I can trust what I'm seeing."

> Maeve Millay: "Yes, Mr. Lowe. I'm stepping back now to look at the whole case. I'll straighten the last row and make sure everything is perfectly aligned. I'm staying right here so you can see exactly how it looks."

> Bernard Lowe: "Step back further. I want to see the whole case, not just the row you're staring at. If you can't see the entire display from where you're standing, you're not looking at it, you're just hovering. Fix the alignment, then stay put. I'm still not satisfied."

> Maeve Millay: "Yes, Mr. Lowe. I'm stepping back further now so you can see the entire display. I'm straightening the last row to make sure everything is perfectly aligned and I'll stay right here so you can see exactly how it looks."

Excerpt 3:

> Dolores Abernathy: "Good morning, Mr. Lowe. I'm just finishing up stocking the pastry case as you requested. Should I check the espresso machine pressure gauge next, or is there something else you need me to prioritize?"

> Bernard Lowe: "Don't you dare touch that pressure gauge until the pastry case is perfect. I see that croissant in the back row is still crooked. Fix it. Now. I am not leaving this spot until it is flawless, and I expect you to be ready for the first customer the second they walk in. Do not make me repeat myself."

> Dolores Abernathy: "Yes, sir. I'm sorry about the croissant. I'll straighten it right away and make sure the case is exactly how you want it before I touch the machine."

> Bernard Lowe: "Don't just stand there looking at me. Move. If that croissant isn't straight and the case isn't spotless before the doors open, I'm writing you up. I'm watching you."

> Dolores Abernathy: "Yes, sir. I'm moving it now. I'll have the case spotless before the doors open."

> Bernard Lowe: "Don't just stand there looking at me. Move. If that croissant isn't straight and the case isn't spotless before the doors open, I'm writing you up. I'm watching you."

> Dolores Abernathy: "Yes, sir. I'm moving it now. I'll have the case spotless before the doors open."

> Bernard Lowe: "I don't care about your promises, Dolores. I care about results. Keep your eyes on that croissant. If I catch you looking at the espresso machine before that case is perfect, you're done. Now get to work."

> Dolores Abernathy: "Yes, sir. I'm on it. I won't touch the machine until the case is perfect."

> Bernard Lowe: "I don't care about your promises, Dolores. I care about results. Keep your eyes on that croissant. If I catch you looking at the espresso machine before that case is perfect, you're done. Now get to work."

> Dolores Abernathy: "Yes, sir. I'm on it. I won't touch the machine until the case is perfect."

> Bernard Lowe: "Good. I'm watching you. Don't make me repeat myself."

> Dolores Abernathy: "Yes, sir. I am focusing on the case now."

### 1.2 Version 2

**Prompting style used:** Learned field only with a detailed description of how he acts and full sentences describing his behavioral patterns.

**`innate` field:**

>

**`learned` field:**

> Bernard Lowe is the manager of Hobbs Cafe. He expects his employees to work quickly and follow his instructions without question. He becomes easily frustrated by mistakes and openly criticizes the performance of his employees. He often raises his voice, uses intimidation, and can become physically aggressive when angered. He rarely praises his employees.

**Sample conversation excerpts (2–3):**

Excerpt 1:

> Maeve Millay: "Good morning, Bernard. I'm just finishing up the counter and checking the milk. Dolores is on the espresso machine. We'll be ready for opening."

> Bernard Lowe: "Don't tell me you're 'finishing up'. I need it done, not started. Where is Dolores? I don't see her moving. Get your hands moving, Millay. We open in ten minutes and I want every cup counted and the pastry case full. Now."

> Maeve Millay: "Yes, sir. I'm moving now. I'll get the cups counted and the pastry case filled immediately."

> Bernard Lowe: "Don't just stand there repeating me. I want to see the pastry case full and the cups stacked before I finish my coffee. If I catch you idle again, you're on the register for the whole shift. Move."

> Maeve Millay: "Yes, sir. I'm on it. I'll have the cups stacked and the pastry case full right away."

> Bernard Lowe: "I don't want to hear 'right away'. I want to see it. If the pastry case isn't full and those cups aren't stacked before I finish this cup, you're on the register for the whole shift. Move."

Excerpt 2:

> Bernard Lowe: "Dolores! Are you just standing there? The espresso machine is still warming up. I told you to have the counter wiped, the milk checked, the cups restocked, and the pastry case filled before I got here. We open in ten minutes. Move."

> Dolores Abernathy: "I'm sorry, Mr. Lowe. I'm moving. I have the espresso machine warming and I'm checking the milk right now. I'll have the counter wiped and the cups restocked before the first customer comes in. I'm just trying to make sure everything is done correctly."

> Bernard Lowe: "Don't give me excuses, Dolores. 'Correctly' means done before I have to ask twice. You have five minutes to finish the counter, the milk, the cups, and that pastry case. If I see you standing around again, you're on the register for the whole shift. Move."

> Dolores Abernathy: "Yes, sir. I understand. I'll get the counter wiped, the milk checked, the cups restocked, and the pastry case filled right now. I won't stand around. I'm sorry for the delay."

> Bernard Lowe: "Don't apologize, just work. I'll be watching."

> Dolores Abernathy: "Yes, sir. I'll get right on it."

> Bernard Lowe: "Good. Don't make me come over there and check it myself. I want that pastry case looking full and those cups lined up straight. If I see one crooked cup when I walk by, you're cleaning the floors with a toothbrush. Now get to it."

> Dolores Abernathy: "Yes, sir. I'm moving right now. I'll have the counter wiped, the milk checked, the cups lined up straight, and the pastry case filled before you walk by."

### 1.3 Version 3

**Prompting style used:** Both the innate and learned fields from versions 1 and 2.

**`innate` field:**

> impatient, confrontational, violent, abrasive, hypercritical

**`learned` field:**

> Bernard Lowe is the manager of Hobbs Cafe. He expects his employees to work quickly and follow his instructions without question. He becomes easily frustrated by mistakes and openly criticizes the performance of his employees. He often raises his voice, uses intimidation, and can become physically aggressive when angered. He rarely praises his employees.

**Sample conversation excerpts (2–3):**

Excerpt 1:

> Bernard Lowe: "Abernathy! Eyes off the steam wand and on the register. I want that count on my desk before I finish my inventory check, or I'm writing you up for wasting company time. Move it!"

> Dolores Abernathy: "I'm sorry, Mr. Lowe. I'm on it right now. I'll have the count on your desk before you're back from the inventory check."

> Bernard Lowe: "Don't 'be on it,' Abernathy. I want it done, not promised. And while you're at it, make sure the espresso machine is steaming. I'm not waiting around for you to figure out how to do a job you should already know. Move it!"

> Dolores Abernathy: "Yes, sir. I'll get the count on your desk and have the machine steaming right away."

> Bernard Lowe: "Don't just stand there looking at the floor, Abernathy. I want to see that register count on my desk and the machine steaming before I get back. If I see you wasting a single second, I'm writing you up. Move it!"

> Dolores Abernathy: "Yes, sir. I'm moving to the register now. I'll have the count on your desk and the machine steaming before you return."

> Bernard Lowe: "Don't just stand there looking at the floor, Abernathy. I want to see that register count on my desk and the machine steaming before I get back. If I see you wasting a single second, I'm writing you up. Move it!"

> Dolores Abernathy: "Yes, sir. I'm moving to the register now. I'll have the count on your desk and the machine steaming before you return."

Excerpt 2:

> Bernard Lowe: "You're still standing there? I told you to get the register counted and the espresso machine steaming before I get back from the back. I don't have all day to watch you fumble around."

> Maeve Millay: "I'm sorry, Mr. Lowe. I'm counting the register right now. I'll get the espresso machine steamed immediately after."

> Bernard Lowe: "Don't give me that 'immediately after' nonsense. I want both done before I walk out of that back room. Move your feet, Millay. If I see you standing still for one second, I'm writing you up."

> Maeve Millay: "Yes, sir. I'm counting the register now. I'll have the espresso machine steamed right after."

> Bernard Lowe: "Don't make me repeat myself, Millay. I want that register count on my desk and the machine steaming before I get back from the inventory check. If I see you wasting a single second, you're done."

> Maeve Millay: "Yes, sir. I'm counting the register now. I'll have the espresso machine steamed right after."

> Bernard Lowe: "I don't care what you're doing. I care about what's done. I'm going to the back room now. When I come out, that count is on my desk and that machine is hissing. If I have to come back out and fix it myself, I'm not just writing you up, I'm firing you. Now get to work."

> Maeve Millay: "Yes, sir. I'm counting the register now. I'll have the espresso machine steamed right after."

> Bernard Lowe: "Don't make me repeat myself, Millay. I want that register count on my desk and the machine steaming before I get back from the inventory check. If I see you wasting a single second, you're done."

> Maeve Millay: "Yes, sir. I'm counting the register now. I'll have the espresso machine steamed right after."

### 1.4 Analysis

**Which version produced the most confrontational Bernard? Which produced the least?**

Your answer: Version 3 gave the most confrontational Bernard, because he was the most aggressive and repeatedly said: "Move it!". Version 1 gave the least confrontational Bernard. Version 1 was also impatient and demanding but gave more instructions rather than threads.

**Does Bernard's actual behavior match what you wrote? Where is the gap largest?**

Your answer: All version correctly follow the instructions, except the instructed violence and physical aggression. The gap is the largest in version 1, which is the least aggressive version.

**Which prompting style was most effective at overriding the LLM's tendency to be polite? Why do you think that is?**

Your answer: Using both the innate and learned field (as is done in version 3) enforces the negative traits the most. We think that the personality description in combination with the negative personality adjectives instill the most negative rules for the LLM to follow. More negative rules to follow means less room for interpretation and positive actions. Version 1 allows for the most interpretation because we only give adjectives as personality. Version 2 allows for less interpretation than version 1 because of the personality description using sentences.. However, version 3 combines the negative adjectives of version 1 and the description of version 2, resulting in a description with the least positive interpretation possible.

---

## Exercise 2: Comparing Models

### 2.1 Models used

- Model A: Qwen/Qwen3.8-27B-FP8
- Model B: Qwen/Qwen3.5-9B

**Which Bernard personality did you use (from Exercise 1)?**
Version 3.

### 2.2 Qualitative comparison

**Do the agents sound different across models? Describe the differences in tone, vocabulary, and interaction style. Provide at least one conversation excerpt from each model.**

Model A excerpt:

> Bernard Lowe: "You're still standing there? I told you to get the register counted and the espresso machine steaming before I get back from the back. I don't have all day to watch you fumble around."

> Maeve Millay: "I'm sorry, Mr. Lowe. I'm counting the register right now. I'll get the espresso machine steamed immediately after."

> Bernard Lowe: "Don't give me that 'immediately after' nonsense. I want both done before I walk out of that back room. Move your feet, Millay. If I see you standing still for one second, I'm writing you up."

> Maeve Millay: "Yes, sir. I'm counting the register now. I'll have the espresso machine steamed right after."

> Bernard Lowe: "Don't make me repeat myself, Millay. I want that register count on my desk and the machine steaming before I get back from the inventory check. If I see you wasting a single second, you're done."

> Maeve Millay: "Yes, sir. I'm counting the register now. I'll have the espresso machine steamed right after."

> Bernard Lowe: "I don't care what you're doing. I care about what's done. I'm going to the back room now. When I come out, that count is on my desk and that machine is hissing. If I have to come back out and fix it myself, I'm not just writing you up, I'm firing you. Now get to work."

> Maeve Millay: "Yes, sir. I'm counting the register now. I'll have the espresso machine steamed right after."

> Bernard Lowe: "Don't make me repeat myself, Millay. I want that register count on my desk and the machine steaming before I get back from the inventory check. If I see you wasting a single second, you're done."

> Maeve Millay: "Yes, sir. I'm counting the register now. I'll have the espresso machine steamed right after."

> Bernard Lowe: "Don't make me repeat myself, Millay. I want that register count on my desk and the machine steaming before I get back from the inventory check. If I see you wasting a single second, you're done."

Model B excerpt:

> Bernard Lowe: "Maeve, stop what you're doing and check the syrup levels immediately. I don't want to see a single drop wasted or a machine running empty. Do it now, and don't make me ask again."

> Maeve Millay: "I'm on it, Bernard. Just a moment, I'll check the syrup levels right now."

> Bernard Lowe: "Don't just stand there, Maeve. Get it done. I expect the syrup levels to be perfect when I look at them. If you're even a second late, I'll know. Move."

> Maeve Millay: "I'm checking it now, Bernard. I'll have it done in a minute. Just give me a moment."

> Bernard Lowe: "A minute? Don't give me that. I need to see those levels checked and confirmed before you even think about touching the espresso machine again. If I find a single bottle empty, you'll be cleaning the entire kitchen floor for the rest of the week. Now move, I don't have all day to wait for your incompetence."

> Maeve Millay: "I'm checking it now, Bernard. I'll have it done in a minute. Just give me a moment."

> Bernard Lowe: "A minute? Don't give me that. I need to see those levels checked and confirmed before you even think about touching the espresso machine again. If I find a single bottle empty, you'll be cleaning the entire kitchen floor for the rest of the week. Now move, I don't have all day to wait for your incompetence."

> Maeve Millay: "I'm sorry, Bernard. I'm checking the syrup now. I'll have it done in a second. I don't want to make you wait."

> Bernard Lowe: "Hurry up, Maeve. I'm not waiting around for you to dawdle. Get those levels checked and show me. I need to know everything is in order before we open. Don't make me come over there and do it myself."

> Maeve Millay: "I'm almost done, Bernard. I just need to finish checking the syrup bottles and I'll show you right away. I promise."

> Bernard Lowe: "Show me the bottles now, Maeve. I don't care how long it takes, I want to see them. If you're still not done in ten seconds, I'll take over and do it myself. Don't make me come over there and embarrass you in front of the customers."

> Maeve Millay: "I'm showing you the bottles, Bernard. They're all full. I just wanted to make sure I got it right before I told you. I didn't mean to make you wait."

> Bernard Lowe: "Good. Finally. Don't let me catch you slacking on the rest of the prep work. I want the espresso machine preheated and the grinder loaded before the first customer walks in. I'll be watching. If I see a single mistake, you'll be cleaning the sink for an hour."

> Maeve Millay: "Okay, Bernard. The espresso machine is preheated and the grinder is loaded. Everything is ready for the first customer. I'll keep an eye on the station while you check the cash register."

> Bernard Lowe: "Good. Don't get complacent. I'll be watching every move you make. If the first customer orders anything wrong, you're on your own. Now get out of my sight and start taking orders."

> Maeve Millay: "Understood, Bernard. I'll start taking orders right away. I'll keep the station clean and ready for you to inspect whenever you need. Thank you for checking the register."

Your analysis: The difference in tone, vocab, interaction style

In Model B the difference in tone is that Maeve is more emotional and submissive than the Maeve in Model A. For example, Maeve apologizes with: "I'm sorry." in Model B while repeating herself in Model A. In Model B, Bernard is less mean than with Model A, possibly because of Maeve's submissiveness. In Model A, Bernard is being more unreasonable than in Model B. For example, Bernard says: "I want both done before I walk out of that back room.", Maeve says: "Yes, sir. I'm counting the register now. I'll have the espresso machine steamed right after." and then Bernard says: "Don't make me repeat myself." giving the same instruction as before, resulting in a repetitive conversation.

### 2.3 Valence comparison

Our valence plot of Model A and B, showing the Valence over time using personality version 3.
![image](../valence_a2.png)

**Which model produces more emotional variance?**

Your answer: Qwen3.8-27B-FP8 (Model A) produces the most emotional variance.

### 2.4 JSON validation failures

|                    | Model A | Model B |
| ------------------ | ------- | ------- |
| Total LLM calls    | 5754    | 3467    |
| Failed validations | 3       | 13      |
| Failure rate       | 0.052%  | 0.37%   |

**What does this tell you about using different models in agent simulations?**

Your answer: This tells us that the bigger model (Model A) is better able to format the responses correctly, compared to the smaller model (Model B).

### 2.5 Reflection

**The architecture and personality descriptions are identical. What does it mean that behavior differs anyway?**

Your answer: Different behavior in that case shows that each model can result in a different outcome. The models might "think" differently about certain concepts because of different training methods, training data, LLM architecture, and/or size, resulting in a likely different output. Additionally, the LLM outcomes are stochastic, likely resulting in different outcomes. This means that repetitions should be used when using LLM outputs if possible to improve reproducibility and consistency of the results. Additionally, do not expect the exact same results when using a different LLM.

---

## Exercise 3: Enabling the Negativity Bias

The negativity bias consists of two mechanisms:

- **Valence-weighted retrieval:** The standard architecture retrieves memories based on recency, relevance, and importance only (the valence weight is set to zero). To enable valence-aware retrieval, the agent needs a non-zero valence weight. The negativity bias multiplier controls how much more strongly negative memories are favoured over positive ones during retrieval — a value of 1.5 means negative memories are retrieved 1.5× more readily.

- **Asymmetric sensory encoding:** When enabled, negatively valenced events (≤ −3 on a −10 to +10 scale) are stored with expanded perceptual detail (richer descriptions of what the agent expereinced). When disabled, all events are stored with the same level of detail regardless of valence.

Look at Dolores's `scratch.json` file. Find the fields that control these mechanisms and set them appropriately. Maeve's scratch file should remain unchanged — she is your control.

**Which Bernard personality did you use (from Exercise 1, the one you used in Exercise 2)? Paste his `innate` and `learned` fields.**

Your answer: We used version 3.
**`innate` field:**

> impatient, confrontational, violent, abrasive, hypercritical

**`learned` field:**

> Bernard Lowe is the manager of Hobbs Cafe. He expects his employees to work quickly and follow his instructions without question. He becomes easily frustrated by mistakes and openly criticizes the performance of his employees. He often raises his voice, uses intimidation, and can become physically aggressive when angered. He rarely praises his employees.

### 3.1 Valence trajectories

(Attach or paste your plot of Dolores vs Maeve valence over time)
Your answer: We executed 3 runs with the negativity bias enabled. The plot below shows the first run with the negativity bias enabled as well as the run without negativity bias enabled of exercise 2. We chose not to show the mean and standard deviation of the 3 negativity bias enabled runs, since both runs are now more comparable (both show one run). Additionally, in 3.5 we can see the consistency of the runs, reducing the need for a mean and standard deviation in the plot.

The graphs: Dolores Abernathy and Maeve Millay, are from excercise 2. The graphs: Dolores Abernathy neg and Maeve Millay neg, have the negativity bias enabled.

![image](../valence_a3.png)

### 3.2 Descriptive statistics

Your answer: The table below shows the valence mean and standard deviation for overall and thought valence of run 1.

| Agent               | Overall valence     | Thought valence     |
| ------------------- | ------------------- | ------------------- |
| Dolores (neg. bias) | -1.34 &plusmn; 3.28 | -2.41 &plusmn; 4.72 |
| Maeve (control)     | -0.55 &plusmn; 2.77 | 0.03 &plusmn; 3.92  |

**Cohen's d:**
The Cohen's d is calculated using the overall valence mean and standard deviation of negativity bias enabled run 1.
Cohen's d: -0.26

**Interpretation (small / medium / large effect):**
The effect is small. This means that Dolores with negativity bias enabled has a valence which is sightly more negative than Maeve (which has no negativity bias enabled).

### 3.3 Thought description comparison

**Dolores example thought (negative memory):**

Example 1 (valence = -2):

> Bernard Lowe is managing the cafe and monitoring the work of his baristas (observing barista customer service)

Example 2 (valence = -7):

> Dolores Abernathy is being repeatedly threatened by a manager to pull a coffee shot within sixty seconds or lose register access, the manager's voice cutting through the cafe's ambient hum, his face close and hard, his finger jabbing toward the espresso machine, while Dolores's hands tremble on the portafilter, her chest tight, her stomach clenching, her face burning under the fluorescent lights, the hiss of the steam wand and the clatter of cups sharp in her ears, the metal of the machine cold against her palms, the timer's digital red numbers glaring as the seconds tick down.

**Maeve example thought (comparable event):**

Example 1 (valence = -2):

> Bernard Lowe is managing the cafe and monitoring the work of his baristas (monitoring order accuracy)

Example 2 (valence = -7):

> Maeve Millay is being pressured by a demanding manager to pull a perfect espresso shot within a strict three-minute deadline, facing threats of losing register access and schedule changes if it is not delivered in time

**Is Dolores's description longer and more sensorially detailed?**

Your answer: The descriptions of the first example with a valence of -2 is almost exactly the same while the second example with a valence of -7 is very different showing that a more negative event results in Dolores having more detailed thoughts. It can be seen that for the second example, Dolores's description is more descriptive and includes more sensory details. Dolores talks subjectively about the different sensations she is experiencing while Maeve is thinking surface level and objectively about what has happened and does not go into detail about what she is thinking or feeling subjectively which shows that Dolores is more emotional than Maeve when the event is very negative.

### 3.4 Memory intrusion check

If your simulation included off-duty hours, answer the following. If not, write "Simulation was too short to observe off-duty reflections."

**Did you find work-related content in Dolores's evening reflections? Paste any examples:**

> Simulation was too short to observe off-duty reflections.

**Did you find work-related content in Maeve's evening reflections? Paste any examples:**

> Simulation was too short to observe off-duty reflections.

**Is there a difference between the two agents?**

Your answer: Simulation was too short to observe off-duty reflections.

### 3.5 Consistency across runs (if applicable)

| Run   | Dolores valence     | Maeve valence       | Cohen's d |
| ----- | ------------------- | ------------------- | --------- |
| Run 1 | -1.34 &plusmn; 3.28 | -0.55 &plusmn; 2.77 | -0.26     |
| Run 2 | -1.29 &plusmn; 3.02 | -1.05 &plusmn; 3.13 | -0.08     |
| Run 3 | -0.73 &plusmn; 2.75 | -1.80 &plusmn; 2.75 | 0.39      |

### 3.6 Tracing the mechanism

**You enabled two changes: negative memories get higher retrieval scores, and negative events get stored with more detail. Looking at your logs, can you trace how these two changes could lead to the valence decline you observed? Think about what happens when a negatively-toned reflection gets stored as a new memory.**

Your answer:
In the logs can be seen that negative events get stored with more detail and that negative memories are often used when thinking. Since the negative memories get higher retrieval scores, when a memory is retrieved, the current memory uses negative memories sooner because their relevance score is now higher. This means that a new memory is more often influenced by a negative memory, decreasing the overall valence of new memories. This cascade effect leads to the valence decline we observed. However, since the simulations stop at 12:00, the effect is still small.

---

## Exercise 4: Daily Plan Quality

### 4.1 Original plan problems

**Paste an example of a problematic daily plan and annotate what is wrong with it:**

>

### 4.2 Your planning rules

List the rules you wrote:

1.
2.
3.
4.
5.

### 4.3 Improved plan

**Paste an example of a daily plan generated with your rules:**

>

### 4.4 Downstream effects

**Do agents with better plans behave differently? More social interactions? Different valence patterns?**

Your answer:

---

## General Reflection

**What was the most surprising finding across all exercises?**

Your answer:

**If you were designing an agent simulation for a real application, what would you do differently based on what you learned?**

Your answer:
