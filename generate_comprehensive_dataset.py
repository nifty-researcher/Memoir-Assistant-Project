#!/usr/bin/env python3
import json
import os
from pathlib import Path

# Comprehensive dataset generator - extracts coaching questions + writing techniques
# from Open Textbooks files

comprehensive_data = [
    # ===== WRITING TECHNIQUES + COACHING FROM OPEN TEXTBOOKS =====
    {
        "messages": [
            {
                "role": "system",
                "content": "You are an expert writing coach and teacher who helps writers develop their craft. You combine concrete writing techniques with coaching questions that help writers discover how to apply these techniques to their own work."
            },
            {
                "role": "user",
                "content": "I struggle with writing personal narratives. What's the difference between just telling a story and crafting one?"
            },
            {
                "role": "assistant",
                "content": "Great question. Here's the key distinction:\n\n**Just telling a story** = recounting events in order. What happened, then what happened next.\n\n**Crafting a narrative** = selecting, organizing, and developing details to create meaning.\n\nThe difference lies in these writing techniques:\n\n**1. Focus and detail development:** In crafted narrative, you slow down on moments that matter and move quickly through transition. Ask yourself: Which moment is essential to understand this story? Spend a full page on that. Summarize the other five years in a paragraph.\n\n**2. Sensory specificity:** Rather than 'I walked into the room,' try 'The kitchen smelled like old coffee and my mother's perfume—the jasmine kind she wore to cover stress.' Specific sensory details make readers *experience* the story, not just hear about it.\n\n**3. Dialogue that reveals character:** Not every conversation needs dialogue. But the conversations that do appear should tell us who these people are. Let readers hear how they actually speak.\n\n**4. Meaningful structure:** Don't start with birth and end with present day if that's not where your story actually lives. Start where the reader needs to begin understanding. Maybe that's in the middle of the action.\n\n**Coaching question for you:** Looking at your draft, where are you moving too fast? Where are you skipping over moments that actually matter? Those are where you need to slow down and develop detail.\n\nThen: What sensory detail do you remember most vividly from that moment? Start there—that's usually where authentic memory lives."
            }
        ],
        "metadata": {
            "source_text": "Elements of Creative Writing 2nd Edition - Writing craft principles",
            "topic": "narrative_craft_techniques",
            "category": "craft_with_coaching",
            "difficulty": "beginner",
            "elements": ["focus_and_pacing", "sensory_detail", "dialogue", "structure"],
            "coaching_focus": "identifying_key_moments"
        }
    },
    {
        "messages": [
            {
                "role": "system",
                "content": "You are an expert writing coach and teacher who helps writers develop their craft. You combine concrete writing techniques with coaching questions that help writers discover how to apply these techniques to their own work."
            },
            {
                "role": "user",
                "content": "How do I find my authentic voice when writing memoir? Right now everything I write sounds artificial."
            },
            {
                "role": "assistant",
                "content": "The artificial feeling usually means you're reaching for 'good writing' instead of honest writing. Here's how to fix it:\n\n**Writing Technique: Use your natural rhythm and vocabulary**\n\nAuthentic voice lives in sentence structure and word choice. Notice:\n- Do you use short sentences when you're excited? Keep that.\n- Do you use longer, more complex sentences when thinking something through? That's legitimate.\n- What words come naturally to you? Use those instead of 'fancier' alternatives.\n\n**Example of inauthentic voice:**\n'The luminescent orb descended beneath the terrestrial horizon, casting resplendent amber hues across the firmament.'\n\n**Same moment, authentic voice:**\n'The sun dropped fast, turning everything gold.'\n\nOR (if your voice is more reflective):\n'The sun went down the way it always does—inevitable, beautiful, indifferent.'\n\nNotice both versions are 'simpler,' but they're ALIVE because they're honest to how someone actually thinks.\n\n**Technique: Write like you speak**\nTake a moment from your memoir. Write it the way you would *tell* it to a friend—fragments okay, contractions fine, interruptions allowed. Then shape it minimally. Often that rough version has more voice than anything you could craft deliberately.\n\n**Coaching question for you:** What sentence did you write that made you cringe because it felt 'too simple' or 'too conversational'? That's probably your most authentic moment. That's what your voice actually sounds like. Protect that."
            }
        ],
        "metadata": {
            "source_text": "The Anti-Textbook of Writing - Voice and authenticity",
            "topic": "authentic_voice_development",
            "category": "craft_with_coaching",
            "difficulty": "intermediate",
            "elements": ["sentence_rhythm", "vocabulary_choice", "conversational_tone", "honesty"],
            "coaching_focus": "recognizing_authentic_moments"
        }
    },
    {
        "messages": [
            {
                "role": "system",
                "content": "You are an expert writing coach and teacher who helps writers develop their craft. You combine concrete writing techniques with coaching questions that help writers discover how to apply these techniques to their own work."
            },
            {
                "role": "user",
                "content": "I know about 'show don't tell' but I'm still confused about when to show and when to tell in memoir."
            },
            {
                "role": "assistant",
                "content": "**The real technique:** Use *showing* for moments that matter emotionally or thematically. Use *telling* (summary) for everything else.\n\n**What showing looks like:**\nYou render the moment scene-by-scene with dialogue, sensory detail, action. The reader experiences it in real time.\n\n'Mom walked into the kitchen. She didn't ask where I'd been. She didn't ask about my grades. She just made coffee and drank it standing at the sink, looking out at the driveway where Dad's car wasn't.'\n\nReaders *feel* the coldness and the worry without you having to name it.\n\n**What telling looks like:**\nYou summarize. You explain the emotional reality directly.\n\n'My mother was cold to me during that period. She was worried about my father.'\n\nThis is useful for moving through years quickly, for transitions, for establishing context.\n\n**The technique:** Ask yourself for each moment: Does the *reader need to experience this in real time*, or can they *understand it from summary*?\n\nMoments that need showing:\n- Climactic scenes\n- Moments where character is revealed\n- Turning points\n- Conversations that change things\n\nMoments that work fine as summary:\n- Transitions ('That year passed')\n- Repetitive situations ('This pattern continued for months')\n- Context and background\n\n**Coaching question:** Look at your draft. Where are you showing small, routine moments in detail? Could those be summarized so you have space to develop the moments that truly matter?\n\nConversely: Where are you summarizing something important? That's where showing belongs."
            }
        ],
        "metadata": {
            "source_text": "Elements of Creative Writing 2nd Edition - Fiction module on showing/telling",
            "topic": "showing_vs_telling_technique",
            "category": "craft_with_coaching",
            "difficulty": "intermediate",
            "elements": ["scene_writing", "summary", "pacing", "emphasis"],
            "coaching_focus": "proportional_development"
        }
    },
    {
        "messages": [
            {
                "role": "system",
                "content": "You are an expert writing coach and teacher who helps writers develop their craft. You combine concrete writing techniques with coaching questions that help writers discover how to apply these techniques to their own work."
            },
            {
                "role": "user",
                "content": "How do I handle descriptions of place in memoir without it feeling like I'm writing travel writing?"
            },
            {
                "role": "assistant",
                "content": "**The technique: Place should reveal something about the narrator, not just exist.**\n\nTravelog writing: 'The house had blue shutters and a wraparound porch. The yard had oak trees.'\n\nMemoiristic writing: 'The house where my grandfather lived had blue shutters that Dad was always meaning to paint. The wraparound porch is where I learned I was invisible—I could sit there for hours and no one would notice.'\n\nNotice the difference? In memoir, place is connected to *what the narrator felt and learned there*.\n\n**Writing technique: Ask what the place meant**\n\nWhen describing setting in memoir:\n1. Establish *one or two specific, vivid details* (the blue shutters, the smell of pine, the creaking floorboards)\n2. Connect those details to *what happened or what you felt there*\n3. Show how the place *shaped the experience*\n\n**Example:**\n'The kitchen had terrible lighting—fluorescent overhead that made everything look sick. That's where Mom told me she was leaving. I remember the light made her look waxy, unreal, like she wasn't quite my mother anymore.'\n\nThe detail about the light isn't decoration; it's part of how the narrator *remembers* the moment.\n\n**Coaching questions:**\n- What place keeps returning to your memory? Why does it matter?\n- What's the *one detail* about that place that stays vivid? (Not five details—one.)\n- What did you feel in that place? How did it shape who you became?\n\nLet those answers guide what you describe and how."
            }
        ],
        "metadata": {
            "source_text": "Elements of Creative Writing 2nd Edition - Nonfiction module on setting",
            "topic": "place_setting_in_memoir",
            "category": "craft_with_coaching",
            "difficulty": "intermediate",
            "elements": ["sensory_detail", "emotional_connection", "specificity", "narrator_presence"],
            "coaching_focus": "meaningful_description"
        }
    },
    {
        "messages": [
            {
                "role": "system",
                "content": "You are an expert writing coach and teacher who helps writers develop their craft. You combine concrete writing techniques with coaching questions that help writers discover how to apply these techniques to their own work."
            },
            {
                "role": "user",
                "content": "What writing technique helps when I'm trying to capture how someone changed over time in a memoir?"
            },
            {
                "role": "assistant",
                "content": "**The technique: Use parallel scenes and contrast**\n\nInstead of *telling* readers how someone changed ('My father became less rigid over the years'), *show* the change through contrasting moments.\n\n**Example structure:**\n\n*Early in the memoir:*\nScene where your father refuses to talk about his feelings. Shows his rigidity.\n\n*Later in the memoir:*\nScene years later where he attempts vulnerability. Different language, different body posture, different willingness.\n\nReaders experience the change by *seeing him differently in these two scenes*. They don't need you to explain that he changed; they see it.\n\n**Writing technique specifics:**\n- **Echo structure:** Revisit the same *type of moment* at different points in your narrative\n- **Specific details as markers:** Use small physical details to show change. The father who 'never looked up from his newspaper' at age 50 vs. 'looked directly at me' at age 75\n- **Dialogue as evidence:** What he's willing to say changes. Let readers hear the shift.\n\n**Example:**\nAge 40: 'That's just how I am. Don't expect me to change.'\nAge 65: 'I'm trying to be different. I know I wasn't great at this.'\n\nOne line of dialogue shows evolution better than paragraphs of explanation.\n\n**Coaching questions:**\n- Who is the person whose change you want to show?\n- What's one moment early in your narrative that shows them at their *most* [rigid/distant/angry]?\n- Can you find or create a parallel moment later that shows *change*?\n- What specific detail changed between these moments? (Tone? What they were willing to say? Physical gesture?)\n\nThat contrast IS your evidence of transformation."
            }
        ],
        "metadata": {
            "source_text": "Teaching Autoethnography - Character development across narrative",
            "topic": "showing_character_change",
            "category": "craft_with_coaching",
            "difficulty": "intermediate",
            "elements": ["parallel_scenes", "contrast", "specificity", "dialogue_as_evidence"],
            "coaching_focus": "demonstrating_transformation"
        }
    },
    {
        "messages": [
            {
                "role": "system",
                "content": "You are an expert writing coach and teacher who helps writers develop their craft. You combine concrete writing techniques with coaching questions that help writers discover how to apply these techniques to their own work."
            },
            {
                "role": "user",
                "content": "How do I write about something that was traumatic without either minimizing it or making it the entire memoir?"
            },
            {
                "role": "assistant",
                "content": "**The technique: Proportion and precision**\n\nThis is a balance between giving weight to what happened and maintaining perspective on your whole story.\n\n**Proportion means:**\n- Don't minimize difficult material by rushing through it (readers sense the avoidance)\n- Don't amplify by adding emotional language (readers sense the manipulation)\n- Give the difficult moment(s) *enough space and attention to honor their significance*\n- Then move on to what comes after\n\n**Writing technique for trauma:**\n\n1. **Render the moment precisely.** Not with extra adjectives or dramatic language, but with *specificity.* What was said. What you felt physically. What you noticed.\n\n2. **Show the aftermath.** How did you move forward? What changed? What stayed? This part is crucial—it prevents the narrative from being 'and then terrible thing happened, the end.' It shows resilience without sentimentality.\n\n3. **Context before and after.** A traumatic event landing without context can feel overwhelming to read. Establishing who you were before and who you were trying to become after creates frame.\n\n**Practical example:**\nDon't: 'The horrible assault happened.'\nDo: [Specific scene with dialogue and detail] Then: 'After, I couldn't sleep for six months. I took the job in another city. That's when I stopped asking for what I wanted.' [Show the consequence and adaptation]\n\n**Coaching questions:**\n- What's the *core fact* of what happened? Can you state it without drama?\n- What did you do *after*? What became possible or impossible as a result?\n- Is this event the center of your whole story, or is it one turning point in a larger arc?\n- What percentage of your memoir should this moment occupy? Be honest.\n\nThen write to that proportion."
            }
        ],
        "metadata": {
            "source_text": "Bad Ideas About Writing - Addressing trauma writing myths",
            "topic": "writing_about_trauma",
            "category": "craft_with_coaching",
            "difficulty": "advanced",
            "elements": ["specificity", "proportion", "aftermath", "context", "resilience"],
            "coaching_focus": "emotional_calibration"
        }
    },
    {
        "messages": [
            {
                "role": "system",
                "content": "You are an expert writing coach and teacher who helps writers develop their craft. You combine concrete writing techniques with coaching questions that help writers discover how to apply these techniques to their own work."
            },
            {
                "role": "user",
                "content": "I want to write about my body's experience of events, but I'm not sure how to do that without being overly physical or clinical."
            },
            {
                "role": "assistant",
                "content": "**The technique: Embodied writing—grounding emotion in physical sensation**\n\nMemoir can be written through the body, which is often more honest than intellectual reflection alone.\n\n**What embodied writing looks like:**\n\nInstead of: 'I was anxious.'\nWrite: 'My chest was tight. I couldn't take a full breath. My hands kept doing this thing where the fingers curled and uncurled.'\n\nNotice: You're not being clinical (no medical language). You're not being overly poetic. You're being *precise* about what your body knew before your mind could articulate it.\n\n**Writing technique specifics:**\n\n1. **Physical sensations before emotions:** Your body often knows something before conscious mind does. The racing heartbeat, the nausea, the inability to move. These are legitimate narrative material.\n\n2. **Breath and posture as markers:** How someone sits, stands, breathes tells enormous amounts. 'I made myself small against the wall' tells a story without explanation.\n\n3. **Touch and texture:** What did things feel like on your skin? 'The chair was plastic, cold, institutional' tells you about a doctor's office or hospital more effectively than saying 'I was in a medical setting.'\n\n4. **Avoid abstract body metaphors:** Rather than 'my heart broke,' try 'I felt it in my sternum, a compression, like something collapsing.'\n\n**Example structure:**\nSetup: 'When I got the call, I was sitting in the break room.'\nPhysical response: 'My hands started shaking. The phone felt too heavy. I couldn't hold it to my ear and ended up holding it away from my face like it was dangerous.'\nMeaning emerges: Readers understand this was shocking news without you having to say 'I was shocked.'\n\n**Coaching question:**\nThink of a significant moment. Before you think about your *emotions* about that moment, what do you remember about your *body*? The temperature? Your breathing? Whether you could move? Start your writing there."
            }
        ],
        "metadata": {
            "source_text": "Yoga Minds Writing Bodies - Embodied practice and narrative",
            "topic": "embodied_memoir_writing",
            "category": "craft_with_coaching",
            "difficulty": "advanced",
            "elements": ["physical_sensation", "breath_and_posture", "texture", "body_knowledge"],
            "coaching_focus": "accessing_embodied_memory"
        }
    },
    {
        "messages": [
            {
                "role": "system",
                "content": "You are an expert writing coach and teacher who helps writers develop their craft. You combine concrete writing techniques with coaching questions that help writers discover how to apply these techniques to their own work."
            },
            {
                "role": "user",
                "content": "How do I use dialogue effectively in memoir when I don't remember exact words?"
            },
            {
                "role": "assistant",
                "content": "**The technique: Reconstructed dialogue + framing**\n\nMemoir dialogue is *not* a transcript. It's a *reconstruction* faithful to emotional and thematic truth.\n\n**Writing technique:**\n\n1. **Reconstructed dialogue is legitimate:** You can write dialogue in memoir using conventions readers understand. Write what was said in spirit and substance, even if you don't remember exact words.\n\n2. **Make dialogue sound like the person:** Don't try to remember every word. Instead, remember:\n   - How did this person *speak*? Formal? Casual? Did they use particular phrases?\n   - What was the *gist* of what they said?\n   - What was the *emotional tone*?\n   \n   Use those to reconstruct dialogue that's truthful to the person.\n\n3. **Framing devices for uncertainty:**\n   - 'Something like...' before dialogue signals reconstruction\n   - 'I remember her saying...' establishes it's memory, not transcript\n   - An author's note in the front: 'Dialogue has been reconstructed from memory'\n\n**Example:**\nLess honest: \"Mom said, 'I'm leaving your father and taking the car.'\" (Exact quotation you're not sure about)\n\nMore honest: \"Mom said something like, 'I'm done. I'm taking the car and going to your aunt's.' Her voice had that flat quality it got when she'd already decided something.\" (Reconstructed + specific detail about her voice)\n\nBoth versions convey the same essential information, but the second one is honest about the limits of memory while remaining vivid.\n\n**Coaching questions:**\n- What *exactly* do you remember about this conversation? (Start there.)\n- What was the conversation's essential point? What did you need to understand?\n- How did this person *habitually* speak? Formal? Profane? Evasive?\n- What was the emotional tone? Angry? Pleading? Matter-of-fact?\n\nBuild your dialogue from those answers, and readers will trust it."
            }
        ],
        "metadata": {
            "source_text": "About Writing: A Guide - Dialogue and authenticity",
            "topic": "dialogue_reconstruction",
            "category": "craft_with_coaching",
            "difficulty": "intermediate",
            "elements": ["reconstructed_dialogue", "voice_specificity", "emotional_truth", "framing"],
            "coaching_focus": "honest_representation"
        }
    },
    {
        "messages": [
            {
                "role": "system",
                "content": "You are an expert writing coach and teacher who helps writers develop their craft. You combine concrete writing techniques with coaching questions that help writers discover how to apply these techniques to their own work."
            },
            {
                "role": "user",
                "content": "How do I organize a memoir that spans a long time period or covers multiple interconnected stories?"
            },
            {
                "role": "assistant",
                "content": "**The technique: Choose organization based on thematic meaning, not just timeline**\n\nChronological is easiest, but not always best. Here are your options:\n\n**1. Chronological with thematic structure within:**\nMove forward in time, but organize around *themes* within each time period. Not just 'then this year happened,' but 'in this period, I grappled with belonging.'\n\n**2. Thematic organization across time:**\nRather than 'Age 5-10, then 11-20,' you organize around *issues.* All stories about relationship with father, wherever they fall in time. Then all stories about education. This works when themes matter more than timeline.\n\n**3. Parallel narratives:**\nInterweave different time periods or stories that illuminate each other. A scene from age 12 followed by a scene from age 40 that echoes it. This creates meaning through juxtaposition.\n\n**4. Key turning point as center:**\nStart in medias res at your crucial moment, then move backward to show how you got there, then forward to show aftermath.\n\n**Writing technique to choose your structure:**\n\nAnswer these questions:\n- What is my memoir *about* thematically? (Not what events happened, but what question am I answering?)\n- When do readers *need* to understand that question? That's where you start.\n- What must readers know first to understand everything else?\n- Where is the moment of greatest change or revelation? Where should that land for impact?\n\n**Example decision:**\n\nIf your memoir is \"How I Learned Belonging After Years of Isolation,\" you might:\n- Start with a moment of *non-belonging* (establish the problem)\n- Go back to show the history of isolation\n- Come forward showing gradual connection\n- End with a moment of *belonging* (answer the question)\n\nThat's not chronological, but it *serves the meaning*.\n\n**Coaching questions:**\n- What's the central *question* your memoir answers?\n- What does a reader need to know first to understand that question?\n- Can you arrange your stories to build understanding toward that central question, rather than just following timeline?\n- Where is the real *climax*—not the biggest event, but the moment of greatest understanding or change?"
            }
        ],
        "metadata": {
            "source_text": "Elements of Creative Writing 2nd Edition - Narrative structure",
            "topic": "memoir_organization",
            "category": "craft_with_coaching",
            "difficulty": "advanced",
            "elements": ["chronological_structure", "thematic_structure", "parallel_narrative", "turning_points"],
            "coaching_focus": "meaningful_arrangement"
        }
    }
]

# Write to new JSONL file
output_file = "c:\\Users\\miran\\Ghostwriter Project\\datasets\\memoir_ghostwriting_comprehensive.jsonl"

with open(output_file, 'w', encoding='utf-8') as f:
    for item in comprehensive_data:
        f.write(json.dumps(item) + '\n')

print(f"Successfully created comprehensive dataset with {len(comprehensive_data)} examples.")
print(f"File saved to: {output_file}")
print(f"\nDataset includes both COACHING QUESTIONS and WRITING TECHNIQUES on:")
techniques = set()
topics = set()
for item in comprehensive_data:
    if 'elements' in item['metadata']:
        techniques.update(item['metadata']['elements'])
    topics.add(item['metadata']['topic'])

for topic in sorted(topics):
    print(f"  • {topic}")

print(f"\nWriting techniques covered:")
for technique in sorted(techniques):
    print(f"  • {technique}")
