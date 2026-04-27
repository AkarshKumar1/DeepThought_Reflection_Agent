# DeepThought Reflection Agent

A deterministic end-of-day employee reflection system built using a structured decision tree.

---

## 📌 Project Objective

This project was created as part of the DeepThought Fellowship Assignment.

The goal was to design a reflection tool that helps an employee review their day through a guided conversation using **fixed choices**, **deterministic branching**, and **psychological insight**.

Unlike chatbots, this system does **not** use any LLM or AI model at runtime.

Same answers always produce the same path and same output.

---

## 🧠 Core Reflection Framework

The reflection flow is based on three psychological axes:

### 1️⃣ Locus of Control (Victim vs Victor)

Helps the user reflect on whether they viewed events as:

- Things happening to them
- Situations they actively navigated

---

### 2️⃣ Orientation (Contribution vs Entitlement)

Helps the user reflect on whether they focused on:

- Giving value
- Expecting recognition
- Helping others
- Keeping score

---

### 3️⃣ Radius of Concern (Self vs Others)

Helps the user reflect on whether their attention stayed on:

- Personal pressure
- Team outcomes
- Colleague wellbeing
- Customer impact

---

## ⚙️ Why Deterministic Instead of AI Runtime?

This project intentionally avoids runtime AI generation.

### Benefits:

- Predictable outputs
- Repeatable user journeys
- Trustworthy reflections
- Easy to audit logic
- No hallucinations
- Faster execution
- Lower cost

---

## 🏗️ Project Structure

```text
Deepthought_Reflection_Agent/
│── tree/
│   ├── reflection-tree.tsv                    # Main tree logic
│   └── tree-diagram.md                        # Visual flow representation
│
│── agent/
│   ├── main.py                                # Starts the reflection session
│   ├── parser.py                              # Loads TSV tree data
│   └── runner.py                              # Runs tree logic and branching
│
│── transcripts/
│   ├── persona1.md                            # Negative persona sample                       
│   └── persona2.md                            # Positive persona sample 
│
│── README.md                                  # Project overview guide
│── write-up.md                                # Design reasoning document
│── requirements.txt                           # Python dependency list
```

## ▶️ How to Run

### Step 1

Clone repo:

```bash
git clone https://github.com/AkarshKumar1/DeepThought_Reflection_Agent
```

### Step 2

Go to folder:

```bash
cd deepthought-reflection-agent/agent
```

### Step 3

Run:

```bash
python main.py
```

## 💻 Example Output

```bash
Good evening. Let's look at your day.

How would you describe your day overall?

1. Productive
2. Mixed
3. Tough
4. Frustrating
```

The system then continues through all three axes and gives a final summary.

## 🔁 Deterministic Logic Example

  If user selects:

  - Productive
  - Quick adaptation
  - Helped someone
  - Customer impact

Then output path will always remain the same.

No randomness involved.

## 🧪 Technologies Used

- Python 3
- TSV data structure
- CLI Interface
- Rule-based branching engine

## 🎯 Key Design Principles

 - No moralizing tone
 - Reflection over judgment
 - Simplicity over complexity
 - Psychological realism
 - Structured conversation flow

## 🚀 Future Improvements

 If expanded further:

   - Web UI version
   - Save daily history
   - Personal growth dashboard
   - Analytics insights
   - Better adaptive summaries
   - Export reports
