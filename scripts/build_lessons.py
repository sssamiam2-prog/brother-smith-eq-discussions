#!/usr/bin/env python3
"""Generate Willow Cove EQ lesson HTML pages."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LESSONS_DIR = ROOT / "lessons"

SHELL = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#173c34">
<meta name="description" content="{description}">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="EQ Discussions">
<title>{title} · Brother Smith's EQ Discussions</title>
<link rel="manifest" href="../../manifest.webmanifest">
<link rel="apple-touch-icon" href="../../assets/icons/icon-192.png">
<link rel="stylesheet" href="../../assets/eq.css">
</head>
<body>
<header>
  <span class="brand">Brother Smith's Elders Quorum Discussions</span>
  <a href="../../">All lessons ↗</a>
</header>
<div class="shell">
  <main id="content" tabindex="-1"></main>
  <nav class="nav" aria-label="Slide navigation">
    <button id="prev" aria-label="Previous slide">← Back</button>
    <div class="progress">
      <span id="counter" class="counter" role="status" aria-live="polite"></span>
      <div class="track"><div id="bar" class="bar"></div></div>
    </div>
    <button id="next" class="next" aria-label="Next slide">Next →</button>
  </nav>
  <p class="hint">Swipe or use the arrows · Follow along at your own pace</p>
</div>
<dialog id="share">
  <h2>Follow along</h2>
  <p>Scan the quorum QR to open this hub on your phone or tablet.</p>
  <img src="../../assets/qr.png" alt="QR code linking to Willow Cove EQ lessons">
  <p><a href="../../qr-card.html">Open printable QR card ↗</a></p>
  <button id="close">Close</button>
</dialog>
<script>
window.EQ_LESSON = {payload};
</script>
<script src="../../assets/eq-talk-reader.js"></script>
<script src="../../assets/eq-lesson.js"></script>
<script>
if ("serviceWorker" in navigator) {{
  navigator.serviceWorker.register("../../sw.js").catch(function () {{}});
}}
</script>
</body>
</html>
"""


def disclaimer(speaker_possessive: str, talk_url: str) -> str:
    return (
        f'<p class="source">Prepared for an Elders Quorum discussion. '
        f"This is an independent study aid; the questions and summaries are not quotations from the talk.<br>"
        f'<button class="textbtn" onclick="openTalk()">Return to {speaker_possessive} full message</button></p>'
    )


def talk_link(talk_url: str, label: str) -> str:
    return (
        f'<a href="{talk_url}" onclick="event.preventDefault();openTalk(this.href);return false;">'
        f"{label}</a>"
    )


def tools(talk_url: str) -> str:
    return (
        '<div class="tools">'
        '<button class="textbtn" onclick="showShare()">Show QR code</button>'
        '<button class="textbtn" onclick="openTalk()">Read the talk</button>'
        "</div>"
    )


LESSONS = [
    {
        "slug": "drawing-near-to-christ",
        "title": "Drawing Near to Christ",
        "shortTitle": "Drawing Near to Christ",
        "description": "A 20-minute Elders Quorum discussion: Drawing Near to Christ.",
        "talk": "The Gospel of Jesus Christ Is for All",
        "speaker": "President Dallin H. Oaks",
        "talkUrl": "https://www.churchofjesuschrist.org/study/general-conference/2026/10/49oaks?lang=eng",
        "slides": lambda u: [
            {
                "label": "An invitation · 20-minute discussion",
                "title": "Drawing near<br>to Christ",
                "body": (
                    '<p class="lead">One step closer to the Savior.<br>One opportunity to help someone else.</p>'
                    '<div class="pills"><span class="pill">Reflect</span><span class="pill">Discuss</span><span class="pill">Act</span></div>'
                    f'<p class="source">Based on President Dallin H. Oaks’s {talk_link(u, "“The Gospel of Jesus Christ Is for All”")}<br>October 2026 general conference</p>'
                    + tools(u)
                ),
            },
            {
                "label": "01 · Remember · 0–3 minutes",
                "title": "When have you<br>felt close to Him?",
                "body": (
                    '<p class="question">Think of a time you felt close to the Savior. What helped you feel that closeness?</p>'
                    '<p class="secondary">Take a moment to remember. Share a brief experience if you feel comfortable.</p>'
                ),
            },
            {
                "label": "02 · Daily choices · 3–6 minutes",
                "title": "Faith grows<br>through daily effort.",
                "body": (
                    '<blockquote class="quote">“Strong faith requires more than strong desire.”</blockquote>'
                    '<p class="attribution">— President Dallin H. Oaks</p>'
                    '<p class="question">What helps prayer or scripture study become a meaningful connection with Christ?</p>'
                ),
            },
            {
                "label": "03 · Turn toward Him · 6–9 minutes",
                "title": "Make room<br>for the Savior.",
                "body": (
                    '<p class="question">What helps you turn toward Him when life gets busy or difficult?</p>'
                    '<p class="secondary">What has that looked like in your own life?</p>'
                    '<div class="pills"><span class="pill">Prayer</span><span class="pill">Scripture learning</span><span class="pill">Sacrament</span></div>'
                ),
            },
            {
                "label": "04 · Keep coming · 9–12 minutes",
                "title": "Progress can<br>take patience.",
                "body": (
                    '<p class="lead">President Oaks encourages patience with ourselves and others, and humility in our learning.</p>'
                    '<p class="question">What helps us keep coming to Christ when we feel discouraged or have unanswered questions?</p>'
                    '<p class="secondary">You can participate without sharing anything private.</p>'
                ),
            },
            {
                "label": "05 · Support one another · 12–14 minutes",
                "title": "Make room<br>for each other.",
                "body": (
                    '<p class="question">How can our quorum make it easier for a brother to share a struggle and feel supported?</p>'
                    '<p class="secondary">Think about how we listen, follow up, and respond when someone’s experience is different from our own.</p>'
                ),
            },
            {
                "label": "06 · His invitation is for all · 14–18 minutes",
                "title": "Help someone<br>feel remembered.",
                "body": (
                    '<p class="lead">Read <a href="https://www.churchofjesuschrist.org/study/scriptures/bofm/2-ne/26?lang=eng&id=p33#p33" onclick="event.preventDefault();openTalk(this.href,\'2 Nephi 26:33\');return false;">2 Nephi 26:33</a></p>'
                    '<p class="question">What does Christ’s invitation to everyone teach us about how we should treat people?</p>'
                    '<p class="secondary">What could we do this week to help someone feel remembered and included?</p>'
                    '<div class="pills"><span class="pill">Listen</span><span class="pill">Sit beside someone</span><span class="pill">Offer help</span><span class="pill">Reach out</span></div>'
                ),
            },
            {
                "label": "07 · Personal invitation · 18–20 minutes",
                "title": "One step.<br>One person.<br>This week.",
                "body": (
                    '<p class="question">What is one thing I will do this week to draw nearer to Christ—and who could I help along the way?</p>'
                    '<p class="secondary invitation">Pause and write your answer in your own notes. Keep the step simple and specific.</p>'
                    + disclaimer("President Oaks’s", u)
                    + '<div class="tools"><button class="textbtn" onclick="go(0)">Start again</button><a href="../../qr-card.html">Share the presentation ↗</a></div>'
                ),
            },
        ],
    },
    {
        "slug": "quick-to-help-slow-to-judge",
        "title": "Quick to Help, Slow to Judge",
        "shortTitle": "Quick to Help",
        "description": "A 20-minute Elders Quorum discussion on Elder Paul H. Sinclair’s talk.",
        "talk": "Quick to Help, Slow to Judge",
        "speaker": "Elder Paul H. Sinclair",
        "talkUrl": "https://www.churchofjesuschrist.org/study/general-conference/2026/10/56sinclair?lang=eng",
        "slides": lambda u: [
            {
                "label": "An invitation · 20-minute discussion",
                "title": "Quick to help.<br>Slow to judge.",
                "body": (
                    '<p class="lead">A simple, encouraging way to be more like the Savior—one person at a time.</p>'
                    '<div class="pills"><span class="pill">See</span><span class="pill">Help</span><span class="pill">Invite</span></div>'
                    f'<p class="source">Based on Elder Paul H. Sinclair’s {talk_link(u, "“Quick to Help, Slow to Judge”")}<br>October 2026 general conference</p>'
                    + tools(u)
                ),
            },
            {
                "label": "01 · A little child · 0–3 minutes",
                "title": "Help first—<br>or judge first?",
                "body": (
                    '<p class="lead">Elder Sinclair watched a Primary boy stuck to his own jacket button—and a little girl who simply helped.</p>'
                    '<blockquote class="quote">“A true disciple of Jesus Christ is quick to help and slow to judge.”</blockquote>'
                    '<p class="attribution">— Elder Paul H. Sinclair</p>'
                    '<p class="question">When have you seen someone choose help over irritation—and what difference did it make?</p>'
                ),
            },
            {
                "label": "02 · Woman at the well · 3–7 minutes",
                "title": "Look to their<br>possible.",
                "body": (
                    '<p class="lead">Jesus offered living water. He spoke with dignity, listened, and did not hold her hostage to her history.</p>'
                    '<p class="question">What helps us look past someone’s past and see what they can become?</p>'
                    '<p class="secondary">Where do “judging eyes” show up in ordinary life—and what would “helping hands” look like instead?</p>'
                ),
            },
            {
                "label": "03 · Modern-day wells · 7–11 minutes",
                "title": "Ordinary days.<br>Sacred moments.",
                "body": (
                    '<p class="lead">Friends and new members often meet us when they fear judgment but need help.</p>'
                    '<p class="question">Who in our circle might be standing at a “modern-day well” right now?</p>'
                    '<div class="pills"><span class="pill">New members</span><span class="pill">Returning friends</span><span class="pill">Neighbors</span><span class="pill">Coworkers</span></div>'
                ),
            },
            {
                "label": "04 · Dignity, not shame · 11–15 minutes",
                "title": "How we show up<br>matters.",
                "body": (
                    '<p class="question">What words or habits help a brother feel dignity when he is struggling?</p>'
                    '<p class="secondary">What should we leave unsaid—details we do not need—so we can focus on help?</p>'
                ),
            },
            {
                "label": "05 · Small and simple · 15–18 minutes",
                "title": "Help one by one.",
                "body": (
                    '<p class="lead">Elder Sinclair testifies that helping people one by one prepares the world for the Second Coming.</p>'
                    '<p class="question">What is one small, specific act of help you could offer this week—without needing the whole story?</p>'
                    '<div class="pills"><span class="pill">Text</span><span class="pill">Sit with</span><span class="pill">Invite</span><span class="pill">Listen</span></div>'
                ),
            },
            {
                "label": "06 · Personal invitation · 18–20 minutes",
                "title": "This week:<br>help before judgment.",
                "body": (
                    '<p class="question">Who will I help this week—and what will I choose <em>not</em> to judge?</p>'
                    '<p class="secondary invitation">Write one name and one next step. Keep it simple enough to finish before next Sunday.</p>'
                    + disclaimer("Elder Sinclair’s", u)
                    + '<div class="tools"><button class="textbtn" onclick="go(0)">Start again</button><a href="../../qr-card.html">Share the presentation ↗</a></div>'
                ),
            },
        ],
    },
    {
        "slug": "come-unto-christ",
        "title": "Come unto Christ",
        "shortTitle": "Come unto Christ",
        "description": "A 20-minute Elders Quorum discussion on Elder Edward Dube’s talk.",
        "talk": "Come unto Christ",
        "speaker": "Elder Edward Dube",
        "talkUrl": "https://www.churchofjesuschrist.org/study/general-conference/2026/10/45dube?lang=eng",
        "slides": lambda u: [
            {
                "label": "An invitation · 20-minute discussion",
                "title": "Come as you are.<br>Be perfected in Him.",
                "body": (
                    '<p class="lead">We do not need to perfect ourselves to come to Christ. We come to Christ to be perfected.</p>'
                    f'<p class="source">Based on Elder Edward Dube’s {talk_link(u, "“Come unto Christ”")}<br>October 2026 general conference</p>'
                    + tools(u)
                ),
            },
            {
                "label": "01 · Take down the sign · 0–4 minutes",
                "title": "No trespassers.<br>All are invited.",
                "body": (
                    '<p class="lead">As a young missionary, Elder Dube watched President Oaks remove a “Trespassers will be prosecuted” sign.</p>'
                    '<p class="question">Where might an “exclusion sign” still hang—on a building, a culture, or the gate of our own heart?</p>'
                ),
            },
            {
                "label": "02 · Three truths · 4–8 minutes",
                "title": "Come. Surrender.<br>Be perfected in Him.",
                "body": (
                    '<div class="pills"><span class="pill">Come — move toward Him</span><span class="pill">Deny — let go of what holds us back</span><span class="pill">Be perfected — willing heart</span></div>'
                    '<p class="question">Which of these three feels hardest for you right now—and why?</p>'
                    '<p class="secondary">Read Moroni 10:32 if you want the scriptural invitation open while you discuss.</p>'
                ),
            },
            {
                "label": "03 · Best you can · 8–12 minutes",
                "title": "Not perfect—<br>willing.",
                "body": (
                    '<blockquote class="quote">“Randall doesn’t need to be perfect. He needs to do the very best he can.”</blockquote>'
                    '<p class="attribution">— answer Sister Child received in prayer</p>'
                    '<p class="question">How does “best you can” change the way we talk about addiction, doubt, guilt, or grief?</p>'
                ),
            },
            {
                "label": "04 · The adversary’s sign · 12–15 minutes",
                "title": "What tries to<br>keep us out?",
                "body": (
                    '<p class="lead">Addiction, doubt, pride, pain, grief, guilt, materialism—the adversary uses them to say we are unworthy to come.</p>'
                    '<p class="question">How can our quorum help a brother take that false sign down?</p>'
                ),
            },
            {
                "label": "05 · Invite one · 15–18 minutes",
                "title": "Lose yourself<br>helping another.",
                "body": (
                    '<p class="question">Who could you invite this week to come unto Christ—through friendship, a talk, the missionaries, or the temple?</p>'
                    '<p class="secondary">Elder Dube’s promise: as you help another come, you will find help for your own problems.</p>'
                ),
            },
            {
                "label": "06 · Personal invitation · 18–20 minutes",
                "title": "My next step<br>toward Him.",
                "body": (
                    '<p class="question">What is one willing-heart step I will take this week—without waiting to feel “perfect enough”?</p>'
                    '<p class="secondary invitation">Write it down. Keep it specific and doable.</p>'
                    + disclaimer("Elder Dube’s", u)
                    + '<div class="tools"><button class="textbtn" onclick="go(0)">Start again</button><a href="../../qr-card.html">Share the presentation ↗</a></div>'
                ),
            },
        ],
    },
    {
        "slug": "sculpting-of-our-souls",
        "title": "The Sculpting of Our Souls",
        "shortTitle": "Sculpting of Our Souls",
        "description": "A 20-minute Elders Quorum discussion on Sister Tamara W. Runia’s talk.",
        "talk": "The Sculpting of Our Souls",
        "speaker": "Sister Tamara W. Runia",
        "talkUrl": "https://www.churchofjesuschrist.org/study/general-conference/2026/10/13runia?lang=eng",
        "slides": lambda u: [
            {
                "label": "An invitation · 20-minute discussion",
                "title": "God is shaping us<br>into something more.",
                "body": (
                    '<p class="lead">Experience is valuable—and the only way to get it is to go through it.</p>'
                    f'<p class="source">Based on Sister Tamara W. Runia’s {talk_link(u, "“The Sculpting of Our Souls”")}<br>October 2026 general conference</p>'
                    + tools(u)
                ),
            },
            {
                "label": "01 · What we cannot fix · 0–3 minutes",
                "title": "Some knots<br>are not ours to untie.",
                "body": (
                    '<p class="lead">Sister Runia loves fixing things—until her son’s sudden death made clear some things cannot be fixed.</p>'
                    '<p class="question">When have you faced something you could not fix—and what helped you keep trusting God?</p>'
                    '<p class="secondary">Share only what feels safe. Listening is enough.</p>'
                ),
            },
            {
                "label": "02 · Experience for our good · 3–7 minutes",
                "title": "Not an umbrella—<br>a foundation.",
                "body": (
                    '<blockquote class="quote">“All these things shall give thee experience, and shall be for thy good.”</blockquote>'
                    '<p class="attribution">— Doctrine and Covenants 122:7</p>'
                    '<p class="question">How does seeing the gospel as a rock in the storm—not an umbrella from the rain—change our expectations?</p>'
                ),
            },
            {
                "label": "03 · From why to what · 7–11 minutes",
                "title": "I know He loves me—<br>so what now?",
                "body": (
                    '<p class="lead">Nephi: “I know that he loveth his children; nevertheless, I do not know the meaning of all things.”</p>'
                    '<p class="question">What helps you move from “Why is this happening?” to “God loves me—so what is supposed to be happening here?”</p>'
                ),
            },
            {
                "label": "04 · Trust the Designer · 11–15 minutes",
                "title": "Pieces that<br>don’t make sense.",
                "body": (
                    '<p class="lead">Seven-year-old Jaac compared life to Legos: trust the One who designed the plan even without the picture on the box.</p>'
                    '<p class="question">What does “finest faith” look like when your story is not the one you expected?</p>'
                ),
            },
            {
                "label": "05 · Invite the Master · 15–18 minutes",
                "title": "Let Him carve<br>what we cannot.",
                "body": (
                    '<p class="lead">Sister Runia’s brother learned the sculptor’s hand can dig deeper than pride wants—and bring the eyes to life.</p>'
                    '<p class="question">Where might pride be keeping the Savior’s hand out of the work on your soul?</p>'
                    '<p class="secondary">What would inviting Him look like this week—prayer, repentance, asking for help, or simply saying yes?</p>'
                ),
            },
            {
                "label": "06 · Personal invitation · 18–20 minutes",
                "title": "Choose Christ<br>in the carving.",
                "body": (
                    '<p class="question">What is one way I will trust the Master’s hand this week—especially in something I cannot fix?</p>'
                    '<p class="secondary invitation">Write a short sentence you can return to when the carving feels abrupt.</p>'
                    + disclaimer("Sister Runia’s", u)
                    + '<div class="tools"><button class="textbtn" onclick="go(0)">Start again</button><a href="../../qr-card.html">Share the presentation ↗</a></div>'
                ),
            },
        ],
    },
    {
        "slug": "higher-and-holier-fast",
        "title": "A Higher and Holier Fast",
        "shortTitle": "Higher and Holier Fast",
        "description": "A 20-minute Elders Quorum discussion on Elder Ulisses Soares’s talk on fasting.",
        "talk": "A Higher and Holier Fast",
        "speaker": "Elder Ulisses Soares",
        "talkUrl": "https://www.churchofjesuschrist.org/study/general-conference/2026/10/17soares?lang=eng",
        "slides": lambda u: [
            {
                "label": "An invitation · 20-minute discussion",
                "title": "A higher and<br>holier fast.",
                "body": (
                    '<p class="lead">Fasting with joy, prayer, and generosity brings sweeter communion with the Lord.</p>'
                    f'<p class="source">Based on Elder Ulisses Soares’s {talk_link(u, "“A Higher and Holier Fast”")}<br>October 2026 general conference</p>'
                    + tools(u)
                ),
            },
            {
                "label": "01 · Isaiah’s promise · 0–3 minutes",
                "title": "Light. Healing.<br>“Here I am.”",
                "body": (
                    '<p class="lead">Isaiah 58 lifts fasting beyond outward observance—into worship that draws us to God and to His children.</p>'
                    '<p class="question">When have you felt the Lord near after sincere fasting and prayer?</p>'
                ),
            },
            {
                "label": "02 · More than restraint · 3–7 minutes",
                "title": "Align desire<br>with His will.",
                "body": (
                    '<p class="lead">A faithful fast is joined with intentional prayer—not only petition, but trust when answers come differently than expected.</p>'
                    '<p class="question">What would make your next fast feel more like worship and less like a checklist?</p>'
                    '<div class="pills"><span class="pill">Purpose</span><span class="pill">Prayer</span><span class="pill">Joy</span><span class="pill">Trust</span></div>'
                ),
            },
            {
                "label": "03 · The Savior’s pattern · 7–11 minutes",
                "title": "He prepared<br>with fasting.",
                "body": (
                    '<p class="lead">Before His ministry, Jesus sought alignment with the Father through fasting and prayer. Burdens may remain—but heaven draws near.</p>'
                    '<p class="question">How can fasting give us fortitude to endure, not only hope that every burden will disappear?</p>'
                ),
            },
            {
                "label": "04 · Fast offerings · 11–15 minutes",
                "title": "Turn outward<br>in charity.",
                "body": (
                    '<p class="lead">Isaiah’s acceptable fast loosens yokes. Generous fast offerings become consecrated compassion.</p>'
                    '<p class="question">How does connecting our fast to real people in need change the spirit of the day?</p>'
                    '<p class="secondary">Remember: those who cannot fast for health reasons still participate through prayer and offering as they are able.</p>'
                ),
            },
            {
                "label": "05 · Quiet miracles · 15–18 minutes",
                "title": "Softened hearts.<br>Stronger souls.",
                "body": (
                    '<p class="question">Where do you hope a “higher and holier” fast could bring light—in your home, quorum, or a private struggle?</p>'
                ),
            },
            {
                "label": "06 · Personal invitation · 18–20 minutes",
                "title": "My next fast:<br>one holy purpose.",
                "body": (
                    '<p class="question">What one purpose, prayer, or offering will I prepare before the next fast Sunday?</p>'
                    '<p class="secondary invitation">Write it now so the day arrives with intention.</p>'
                    + disclaimer("Elder Soares’s", u)
                    + '<div class="tools"><button class="textbtn" onclick="go(0)">Start again</button><a href="../../qr-card.html">Share the presentation ↗</a></div>'
                ),
            },
        ],
    },
    {
        "slug": "prophets-seers-revelators",
        "title": "Prophets, Seers, and Revelators",
        "shortTitle": "Prophets & Apostles",
        "description": "A 20-minute Elders Quorum discussion on Elder Vaiangina Sikahema’s talk.",
        "talk": "Prophets, Seers, and Revelators",
        "speaker": "Elder Vaiangina Sikahema",
        "talkUrl": "https://www.churchofjesuschrist.org/study/general-conference/2026/10/15sikahema?lang=eng",
        "slides": lambda u: [
            {
                "label": "Conference geek-out · 20-minute discussion",
                "title": "Living prophets<br>on the earth.",
                "body": (
                    '<p class="lead">What a blessing—and a responsibility—to hear the Lord’s servants in our day.</p>'
                    f'<p class="source">Based on Elder Vaiangina Sikahema’s {talk_link(u, "“Prophets, Seers, and Revelators”")}<br>October 2026 general conference</p>'
                    + tools(u)
                ),
            },
            {
                "label": "01 · A costly voyage · 0–4 minutes",
                "title": "They sailed<br>to hear an Apostle.",
                "body": (
                    '<p class="lead">Elder Sikahema’s grandparents buried their infant son mid-voyage—then continued on to sit at the feet of Elder Matthew Cowley.</p>'
                    '<p class="question">What does their sacrifice teach us about how we treat general conference today?</p>'
                ),
            },
            {
                "label": "02 · End the famine · 4–8 minutes",
                "title": "No more famine<br>of hearing the word.",
                "body": (
                    '<blockquote class="quote">“Surely the Lord God will do nothing, but he revealeth his secret unto his servants the prophets.”</blockquote>'
                    '<p class="attribution">— Amos 3:7</p>'
                    '<p class="question">How has a living prophet or apostle recently given you direction you needed?</p>'
                ),
            },
            {
                "label": "03 · Not a light thing · 8–12 minutes",
                "title": "Phones make it easy—<br>hearts can still drift.",
                "body": (
                    '<p class="lead">Doctrine and Covenants 90:5 warns those who receive God’s oracles not to hold them as a light thing.</p>'
                    '<p class="question">What habits help conference messages become lived counsel—not background noise?</p>'
                    '<div class="pills"><span class="pill">Note one invite</span><span class="pill">Discuss at home</span><span class="pill">Revisit midweek</span></div>'
                ),
            },
            {
                "label": "04 · Same voice · 12–15 minutes",
                "title": "By His voice<br>or His servants’.",
                "body": (
                    '<p class="lead">Doctrine and Covenants 1:38: whether by the Lord’s own voice or the voice of His servants, it is the same.</p>'
                    '<p class="question">How do we help each other trust prophetic counsel even when it stretches us?</p>'
                ),
            },
            {
                "label": "05 · Our conference geek-out · 15–18 minutes",
                "title": "What stayed with<br>you this conference?",
                "body": (
                    '<p class="question">Which talk, phrase, or invitation from recent conference are you still chewing on—and why?</p>'
                    '<p class="secondary">Open the floor. Let several brothers share briefly.</p>'
                ),
            },
            {
                "label": "06 · Personal invitation · 18–20 minutes",
                "title": "Treat it as<br>treasure, not light.",
                "body": (
                    '<p class="question">What one prophetic invitation will I act on this week?</p>'
                    '<p class="secondary invitation">Write the invitation and the first action.</p>'
                    + disclaimer("Elder Sikahema’s", u)
                    + '<div class="tools"><button class="textbtn" onclick="go(0)">Start again</button><a href="../../qr-card.html">Share the presentation ↗</a></div>'
                ),
            },
        ],
    },
]


def main() -> None:
    import json

    for lesson in LESSONS:
        slug = lesson["slug"]
        out_dir = LESSONS_DIR / slug
        out_dir.mkdir(parents=True, exist_ok=True)
        payload = {
            "title": lesson["title"],
            "shortTitle": lesson["shortTitle"],
            "talk": lesson["talk"],
            "speaker": lesson["speaker"],
            "talkUrl": lesson["talkUrl"],
            "slides": lesson["slides"](lesson["talkUrl"]),
        }
        html = SHELL.format(
            description=lesson["description"],
            title=lesson["title"],
            payload=json.dumps(payload, ensure_ascii=False),
        )
        (out_dir / "index.html").write_text(html, encoding="utf-8")
        print(f"wrote {out_dir / 'index.html'}")


if __name__ == "__main__":
    main()
