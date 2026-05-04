# 🚢 Maritime Course Demo — Lesson 01
## Fire Drill Deficiency During PSC Inspection

> Bilingual maritime eLearning lesson (English + Arabic) with automated voice-over generation via ElevenLabs API.

---

## 📦 What's Inside | محتويات الحزمة

```
Demo-Lesson-01/
├── 📄 lesson_content.md          ← Full lesson (bilingual, slide-by-slide)
├── 📄 voice_scripts.json         ← All voice-over text + voice settings
├── 🐍 generate_audio.py          ← Auto-generate all MP3s
├── 📄 requirements.txt           ← Python dependencies
├── 📄 .env.example               ← API key template
├── 📄 .gitignore                 ← Protects your API key
├── 📄 README.md                  ← This file
└── 📁 output/                    ← Generated MP3 files appear here
```

---

## 🎯 What You Get After Running

**16 professional MP3 files** (8 English + 8 Arabic) covering:
- Slide 1: Introduction
- Slide 2: Scenario (with PSC Officer voice)
- Slide 3: Wrong Action (with Master voice)
- Slide 4: Consequence
- Slide 5: Correct Action
- Slide 6: Standard Communication (full dialogue)
- Slide 7: Key Takeaways

Total estimated audio: **~6-8 minutes**

---

## ⚙️ Setup Instructions | خطوات التشغيل

### Step 1️⃣ — Get Your ElevenLabs API Key

1. Go to **[elevenlabs.io](https://elevenlabs.io)** → Login
2. Click your profile picture (top right) → **Profile + API Key**
3. Click **Show / Copy API Key**
4. Save it somewhere safe (starts with `sk_...`)

### Step 2️⃣ — Configure API Key

```bash
# Copy the example file
cp .env.example .env

# Edit .env and replace with your real key:
ELEVENLABS_API_KEY=sk_your_real_key_here
```

### Step 3️⃣ — Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4️⃣ — Run the Generator

```bash
python generate_audio.py
```

**What happens:**
1. ✅ Validates your API key
2. ✅ Shows your account usage & remaining characters
3. ✅ Calculates total characters needed for this lesson
4. ✅ Asks for confirmation
5. ✅ Generates all MP3s with progress bar
6. ✅ Saves them in `/output` folder

**Expected time:** 3-5 minutes for all 16 files.

---

## 🎙️ Voice Configuration

The system uses 4 professional voices:

| Voice Role | ElevenLabs Voice | Used For |
|------------|-------------------|----------|
| 🧭 **Narrator (EN)** | Adam | English narration |
| 🧭 **Narrator (AR)** | Adam Multilingual | Arabic narration |
| 👨‍✈️ **Master (Captain)** | Arnold | Captain dialogues |
| 🔍 **PSC Officer** | Antoni | Inspector dialogues |

> 💡 **You can change voices** by editing `voice_scripts.json` → `voice_mapping` section.
> Find more voice IDs at: https://elevenlabs.io/voice-library

---

## 💰 Cost Estimate

This demo lesson uses approximately:
- **English content:** ~3,200 characters
- **Arabic content:** ~3,400 characters
- **Total:** ~6,600 characters

| Your Plan | Available/Month | This Lesson Uses |
|-----------|-----------------|------------------|
| Free | 10,000 | 66% |
| Starter ($5) | 30,000 | 22% |
| Creator ($22) | 100,000 | 6.6% |
| Pro ($99) | 500,000 | 1.3% |

---

## 📤 GitHub Upload Workflow

### How to upload this to GitHub:

1. **Create a new repository** on GitHub (e.g., `maritime-course-psc-mastery`)
2. **Set as Private** (recommended for course content)
3. **Upload files:**
   - Drag & drop the entire `Demo-Lesson-01` folder
   - ✅ The `.gitignore` will automatically protect your API key
4. **Important:** Make sure `.env` is NOT uploaded (it's in `.gitignore`)

### After upload, your team can:
- Clone the repo
- Add their own API key in `.env`
- Run `python generate_audio.py`
- Get all MP3s instantly

---

## 🔄 Customization Tips

### Change Voice for a Specific Slide
Edit `voice_scripts.json`:
```json
"voice": "master_captain"  ← Change to "narrator_en", "psc_officer", etc.
```

### Adjust Voice Settings
```json
"settings": {
  "stability": 0.65,      // Lower = more expressive
  "similarity_boost": 0.75,
  "style": 0.40           // Higher = more emotion
}
```

### Add a New Slide
Add a new entry under `slides[]` in `voice_scripts.json` — the script will pick it up automatically.

### Re-generate Only Failed Files
The script **skips files that already exist**. To regenerate one:
```bash
rm output/slide_03_wrong_intro_en.mp3
python generate_audio.py
```

---

## 🛠️ Troubleshooting

| Problem | Solution |
|---------|----------|
| `❌ API key invalid` | Check `.env` file — make sure no spaces around `=` |
| `❌ Not enough characters` | Upgrade your ElevenLabs plan or wait for monthly reset |
| `❌ Connection error` | Check your internet connection |
| Arabic sounds robotic | Try voice ID `IES4nrmZdUrIVNCMyQRA` or upgrade to Multilingual v2 |
| Files not generating | Make sure `pip install -r requirements.txt` succeeded |

---

## 📚 Lesson Pedagogy

This lesson follows the **Maritime Master Mariner template:**

```
1. Scenario (Real situation onboard)
        ↓
2. Wrong Action (Common mistake)
        ↓
3. Consequence (Real outcome — detention, loss)
        ↓
4. Correct Action (Step-by-step procedure)
        ↓
5. Standard Communication (Professional dialogue)
        ↓
6. Quick Quiz (3 MCQs with IMO references)
```

**IMO References used:**
- SOLAS Chapter III, Regulation 19
- ISM Code, Element 8
- Paris MoU Deficiency Codes 04108 & 01220

---

## 🎯 Next Steps After Audio Generation

1. ✅ **Review all MP3s** for quality
2. ✅ **Combine** with slide visuals (Canva, PowerPoint, or Claudio AI)
3. ✅ **Upload** to your eLearning platform (Thinkific, Teachable, etc.)
4. ✅ **Add background music** (optional — from freesound.org)
5. ✅ **Add sound effects** (VHF static, alarms — optional)

---

## ⚓ Author Notes

This lesson is part of the **Maritime PSC Mastery Course Series** — practical, scenario-based training built on real PSC inspections (Paris MoU & Tokyo MoU).

**License:** Educational use. Modify freely for your courses.

---

*🚢 Stay safe, stay compliant. — Captain*
