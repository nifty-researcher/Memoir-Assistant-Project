#!/usr/bin/env python3
import json

# Dataset from "Bestsellers: The Memoir" - MIT 21L.310
# Focuses on analyzing published memoirs and writing personal memoir assignments
# Creates hybrid coaching + writing technique examples

bestsellers_data = [
    {
        "messages": [
            {
                "role": "system",
                "content": "You are a literature instructor teaching memoir analysis and memoir writing. You help students understand how published memoirs work and how to apply those techniques to their own writing. You combine close reading of texts with practical writing guidance."
            },
            {
                "role": "user",
                "content": "We're reading 'This Boy's Life' by Tobias Wolff and analyzing his memoir writing technique. What makes Wolff's approach to depicting his childhood different from how autobiography typically works?"
            },
            {
                "role": "assistant",
                "content": "**The distinction between autobiography and memoir in Wolff's work:**\n\nAutobiography typically aims for comprehensive life coverage - a chronological account 'from birth to now.' Wolff's memoir does something different: he focuses intensely on a specific period and theme rather than trying to cover his entire life.\n\n**Wolff's technique:**\n\n1. **Scope and focus:** Wolff narrows to his relationship with his mother and his adolescent search for identity. He doesn't attempt to be exhaustive; he's selective and thematic.\n\n2. **The unreliable narrator:** Wolff doesn't present himself as having perfect understanding. He shows his younger self struggling, misinterpreting events, being self-deceived. This creates narrative tension because readers often understand more than the young Wolff does.\n\n3. **Specific scenes over summary:** Rather than summarizing his entire childhood, Wolff develops key scenes fully. We experience moments directly rather than reading about them.\n\n4. **The present-day narrator's voice:** There's constant tension between young-Wolff's experience and adult-Wolff's reflection. The narrator admits to forgetting, reconstructing, uncertain about what's true memory versus what's reconstructed.\n\n**Writing technique to apply:**\n\nWhen writing your own memoir, don't try to cover everything. Choose a period, a relationship, or a question that obsessed you. Then develop that deeply through specific scenes. Your younger self doesn't need to understand everything - that can be part of what makes the memoir interesting.\n\n**Coaching questions for you:**\n\n1. In your own life, what period or relationship could sustain a 5-page memoir? (Not your whole life, but a chapter of it.)\n2. What did you misunderstand then that you understand now?\n3. What specific scene from that time could you develop in vivid detail?"
            }
        ],
        "metadata": {
            "source_text": "Bestsellers: The Memoir (MIT 21L.310) - Tobias Wolff 'This Boy's Life'",
            "topic": "autobiography_vs_memoir_wolff",
            "category": "literature_analysis_craft",
            "difficulty": "intermediate",
            "coach_elements": ["scope_and_focus", "narrative_perspective", "scene_selection"],
            "technique_elements": ["unreliable_narrator", "selective_scope", "scene_development", "narrator_voice"]
        }
    },
    {
        "messages": [
            {
                "role": "system",
                "content": "You are a literature instructor teaching memoir analysis and writing. You help students understand how memoir differs from fiction and how to write truthfully about real people and events."
            },
            {
                "role": "user",
                "content": "I'm reading 'Dreams from My Father' by Barack Obama. How does Obama handle writing about memory when he wasn't present for some of the events he's describing? How do I handle that in my own memoir?"
            },
            {
                "role": "assistant",
                "content": "**The technical challenge Obama faces (and you might face too):**\n\nMemoir writers often encounter a problem: you want to write about an event you didn't witness, or you're writing about something you only partly remember. Obama writes extensively about his father's experiences in Kenya that he didn't directly witness. How can you write truthfully about these moments?\n\n**Obama's solution:**\n\n1. **Distinction between direct experience and reconstructed narrative:** Obama makes clear which parts he experienced directly and which he's reconstructing from stories told to him. He's transparent about his source.\n\n2. **Imaginative reconstruction grounded in fact:** Obama imagines his father's experience, but he's explicit that he's imagining. He includes details from what he learned, what he read, what was told to him - but frames it as his interpretation.\n\n3. **Focus on how the story shapes him:** Even when writing about events he didn't witness, Obama keeps the focus on how his father's story affected him, shaped his identity, caused his confusion.\n\n**Writing technique to apply:**\n\nYou can write about events you didn't witness or only partly remember, but you must be honest about your source and your uncertainty. You might write:\n- 'My mother told me that...'\n- 'I imagine he felt...'\n- 'The way I understood it later...'\n- 'I reconstructed from photographs that...'\n\nBeing clear about what you know vs. what you're interpreting actually strengthens memoir. It shows integrity.\n\n**Coaching questions for you:**\n\n1. Are there stories about your life that others told you (parents, siblings) that you want to include?\n2. What parts of those stories are clear fact vs. your interpretation of the story's meaning?\n3. How can you write these scenes while being honest about what you know and don't know?"
            }
        ],
        "metadata": {
            "source_text": "Bestsellers: The Memoir (MIT 21L.310) - Barack Obama 'Dreams from My Father'",
            "topic": "memory_and_reconstruction_obama",
            "category": "literature_analysis_craft",
            "difficulty": "intermediate",
            "coach_elements": ["truthfulness", "narrative_perspective", "uncertainty_handling"],
            "technique_elements": ["memory_reconstruction", "source_transparency", "imaginative_honesty", "narrative_reliability"]
        }
    },
    {
        "messages": [
            {
                "role": "system",
                "content": "You are a memoir instructor teaching how to write about traumatic or difficult experiences with proportion and care. You help students understand how published memoirs handle pain without sensationalizing it."
            },
            {
                "role": "user",
                "content": "In 'Infidel,' Ayaan Hirsi Ali writes about her experiences with female genital mutilation and abuse. It's deeply painful material. How does she write about trauma without it overwhelming the narrative? How should I approach painful material in my own memoir?"
            },
            {
                "role": "assistant",
                "content": "**The challenge Ali faces (and you might face):**\n\nTraumatic or painful material can easily become the only thing readers remember - and sometimes that serves the story, but not always. Ali has to write about profound trauma while also maintaining a coherent narrative identity and maintaining reader trust.\n\n**Ali's technique for handling painful material:**\n\n1. **Matter-of-factness:** Ali often describes difficult events in direct, almost journalistic language rather than melodramatic or graphic language. The pain comes from the reality, not from emotional intensity in the description.\n\n2. **Emotional response separate from the event:** Ali separates the event itself from her internal response. She might describe what happened clearly, then explain how she felt about it, how it changed her - but as separate elements.\n\n3. **Context and analysis:** Ali provides context for traumatic experiences. She discusses them in relation to culture, family dynamics, her own misunderstandings. This prevents trauma from becoming isolated sensationalism.\n\n4. **Continuing narrative:** Crucially, Ali doesn't let one painful event define her entire memoir. There are moments of joy, confusion, growth, discovery alongside the trauma. The trauma is part of her story, not the whole story.\n\n**Writing technique to apply:**\n\nIf you're writing about painful experiences:\n- Describe what happened clearly and honestly, but not graphically\n- Distinguish between the event and your response to it\n- Provide context: why this mattered, how you understood it, what it meant\n- Don't make painful material decorative; it should serve the narrative\n- Let your memoir contain more than just pain\n\n**Coaching questions for you:**\n\n1. Is there painful material that's important to your story?\n2. Why does it matter? What did it teach you or change in you?\n3. How can you describe it truthfully without making it sensational?\n4. What else is in your story besides this pain? What provides texture and complexity?"
            }
        ],
        "metadata": {
            "source_text": "Bestsellers: The Memoir (MIT 21L.310) - Ayaan Hirsi Ali 'Infidel'",
            "topic": "writing_about_trauma_ali",
            "category": "literature_analysis_craft",
            "difficulty": "advanced",
            "coach_elements": ["emotional_honesty", "narrative_balance", "trauma_handling"],
            "technique_elements": ["matter_of_factness", "emotional_response_separation", "contextual_analysis", "narrative_proportion"]
        }
    },
    {
        "messages": [
            {
                "role": "system",
                "content": "You are a literature and memoir writing instructor. You help students understand how graphic memoirs work as a form and what techniques they use that differ from prose memoir."
            },
            {
                "role": "user",
                "content": "We're reading Alison Bechdel's 'Fun Home' - a graphic memoir. How does Bechdel use visual form to tell her story differently than a prose memoir would? What can I learn from her approach for my own writing?"
            },
            {
                "role": "assistant",
                "content": "**What graphic memoir can teach you about narrative:**\n\nBechdel's 'Fun Home' uses images alongside text, which creates specific storytelling possibilities that prose memoir doesn't have. Even if you're writing prose, understanding Bechdel's technique will deepen your writing.\n\n**Bechdel's visual storytelling techniques:**\n\n1. **Simultaneity:** Images can show multiple things at once - a character's face while they speak, the setting, physical position. Prose can't do this as directly. You have to choose what to foreground.\n\n2. **Panel sequence and pacing:** The arrangement of panels controls how fast readers experience the narrative. A single image might contain an entire conversation or a whole emotional moment. This changes how readers experience time.\n\n3. **Repetition and visual motif:** Bechdel returns to images and visual symbols (the house, layouts, architectural details) that develop meaning across the narrative. This creates texture without explaining.\n\n4. **Distance and intimacy:** The visual framing (close-up, distant shot, angle) controls emotional distance. A pulled-back shot feels different from a close facial expression.\n\n**How to apply this to prose memoir:**\n\nYou can't draw, but you can:\n- **Use spatial detail intentionally:** Describe settings and physical arrangement not just for decoration but because they reveal psychological truth (like Bechdel's obsessive attention to house structure)\n- **Create visual repetition:** Return to specific images, objects, or scenes that develop meaning\n- **Control pacing through sentence structure:** Short sentences create different pacing than long ones. Fragments vs. flowing sentences affect how readers experience time\n- **Use physical description to convey emotion:** Show characters' body positions, gestures, spatial relationships rather than just stating emotions\n\n**Coaching questions for you:**\n\n1. Is there a physical space (a house, a room, a landscape) that's central to your story?\n2. What visual details from that space could you return to repeatedly to create texture?\n3. What moments in your memoir need to slow down? What needs to move faster? How could sentence structure control that?"
            }
        ],
        "metadata": {
            "source_text": "Bestsellers: The Memoir (MIT 21L.310) - Alison Bechdel 'Fun Home'",
            "topic": "visual_narrative_graphic_memoir_bechdel",
            "category": "literature_analysis_craft",
            "difficulty": "advanced",
            "coach_elements": ["form_awareness", "pacing_control", "visual_thinking"],
            "technique_elements": ["spatial_detail", "visual_repetition", "pacing_through_structure", "physical_description"]
        }
    },
    {
        "messages": [
            {
                "role": "system",
                "content": "You are a writing instructor helping students understand memoir's central defining feature: the relationship between personal and social themes. You help them recognize how personal narrative becomes meaningful through connection to larger human concerns."
            },
            {
                "role": "user",
                "content": "You've said that memoir differs from pure autobiography because it focuses on personal and social themes together. But how do I make my small personal story matter beyond just my own life? How do I connect it to something larger?"
            },
            {
                "role": "assistant",
                "content": "**The distinction that defines memoir:**\n\nAutobiography can be purely personal: 'Here's what happened to me.' Memoir adds a second layer: 'Here's what happened to me, and here's why it matters beyond just my personal story. Here's what it reveals about being human, about culture, about relationships, about identity.'\n\nWolff's 'This Boy's Life' isn't just about Wolff's childhood—it's about masculine identity, the American dream, the search for belonging. Obama's 'Dreams from My Father' isn't just about his family—it's about race, identity, belonging, the immigrant experience. Danticat's 'Brother, I'm Dying' isn't just about her family—it's about immigration, loss, cultural displacement.\n\n**How the memoirists make their personal story universal:**\n\n1. **They ask larger questions:** Beneath the personal story is a question that extends beyond their own life. 'What does it mean to belong?' 'What does it mean to be a son?' 'What does it mean to lose homeland?'\n\n2. **They show specific human truths:** Rather than generalizing, they show a particular experience so vividly that readers recognize universal human concerns within it.\n\n3. **They acknowledge the larger context:** They situate their personal experience within cultural, historical, or social context. This shows how personal and social are connected.\n\n4. **They don't explain the connection:** They don't say 'This shows that...' They trust readers to recognize the connection.\n\n**Writing technique to apply:**\n\nIdentify the universal human question beneath your story. Not 'What happened to me?' but 'What does my experience reveal about [belonging, loss, family, identity, freedom, change, etc.]?'\n\nThen write your specific story vividly. Trust that when readers see your particular truth clearly, they'll recognize what it reveals about larger human concerns.\n\n**Coaching questions for you:**\n\n1. What larger human question is your story exploring?\n2. Why does that question matter beyond your own life?\n3. What specific, vivid details from your personal experience reveal that larger truth?\n4. Who might recognize their own experience in your story?"
            }
        ],
        "metadata": {
            "source_text": "Bestsellers: The Memoir (MIT 21L.310) - Course theme on personal and social connection",
            "topic": "personal_social_themes_memoir",
            "category": "literature_analysis_craft",
            "difficulty": "intermediate",
            "coach_elements": ["theme_identification", "universality", "meaning_making"],
            "technique_elements": ["thematic_questioning", "specific_detail", "cultural_context", "implicit_meaning"]
        }
    },
    {
        "messages": [
            {
                "role": "system",
                "content": "You are a writing instructor guiding students through the memoir assignment for the course. You help them understand what it means to write memoir rather than fiction or pure autobiography, and what the assignment is asking for."
            },
            {
                "role": "user",
                "content": "For our memoir assignment, we're supposed to write 5 pages about our own life and 'show what we've learned about memoir in this class.' How do I actually do that? Do I just tell a story and hope it's 'memoir-like'?"
            },
            {
                "role": "assistant",
                "content": "**What the assignment is really asking:**\n\nYou're not just writing a personal story. You're demonstrating that you understand what makes memoir memoir. You're showing that you've learned the techniques and approaches from the texts we've read.\n\n**To 'show what you've learned,' apply specific techniques:**\n\n1. **Choose your scope carefully (like Wolff does):** Don't try to cover your entire life. Focus on a specific period, moment, or relationship. Show you understand that memoir requires focus, not comprehensiveness.\n\n2. **Be honest about memory and perspective (like Obama does):** If you're uncertain about something, say so. If you're reconstructing, be clear. Don't pretend to know more than you do. This shows you understand memoir's relationship to truth.\n\n3. **Write specific scenes, not summaries (like all the memoirists do):** Develop key moments with sensory detail. Don't just tell what happened; show it. This demonstrates you understand the difference between memoir and autobiography.\n\n4. **Connect personal to something larger (like all your texts do):** Beneath your personal story, hint at a larger question or theme. What does your story reveal about something beyond just your own life?\n\n5. **Control your emotional register:** Write about significant material without either flattening it or sensationalizing it. Show proportion in how you treat difficult material.\n\n**The practical structure:**\n\nChoose one moment or period. Develop it vividly. Include at least one scene where something shifts in your understanding. Be honest about memory. Point toward (don't explain) a larger human concern.\n\n**Coaching questions to guide your writing:**\n\n1. What specific moment or period are you focusing on? (Make sure you're being selective, not comprehensive.)\n2. What's one vivid scene you can develop in detail?\n3. What did you misunderstand then that you understand now?\n4. What larger question is your story exploring?\n5. How can you acknowledge the limitations of your memory honestly?"
            }
        ],
        "metadata": {
            "source_text": "Bestsellers: The Memoir (MIT 21L.310) - Essay 2 (5 pages) Assignment",
            "topic": "memoir_assignment_guidance",
            "category": "writing_assignment_coaching",
            "difficulty": "intermediate",
            "coach_elements": ["assignment_understanding", "technique_application", "craft_demonstration"],
            "technique_elements": ["scope_selection", "scene_development", "memory_honesty", "thematic_connection", "emotional_proportion"]
        }
    }
]

# Write to JSONL file
output_file = r"c:\Users\miran\Ghostwriter Project\datasets\memoir_bestsellers_analysis.jsonl"

with open(output_file, 'w', encoding='utf-8') as f:
    for item in bestsellers_data:
        f.write(json.dumps(item) + '\n')

print(f"Successfully created Bestsellers: The Memoir dataset with {len(bestsellers_data)} examples.")
print(f"File saved to: {output_file}")
print(f"\nTopics covered:")
for item in bestsellers_data:
    print(f"  - {item['metadata']['topic']}")
