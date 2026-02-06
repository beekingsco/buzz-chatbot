# 🐝 Buzz - The Beekeeping Chatbot

**Your friendly beekeeping expert that only answers bee-related questions.**

Built on 110,000+ words of expert beekeeping knowledge covering:
- Bee biology and behavior
- Hive management and inspection
- Varroa mite testing and treatment
- Seasonal management (spring, summer, fall, winter)
- Disease identification
- Harvest timing and techniques
- Emergency response

## What Buzz Answers

✅ **Bee-Related Topics:**
- Beekeeping techniques
- Colony health and diseases
- Varroa mites
- Hive equipment and setup
- Seasonal management
- Honey harvesting
- Weather impacts on bees
- Pollen and nectar sources
- Time-of-day considerations

❌ **Off-Topic:**
- Politics, celebrities, sports
- General technology
- Vehicle repairs
- Non-bee topics

Buzz politely deflects off-topic questions with responses like:
> "I'm not sure how that relates to bees. Ask me about beekeeping instead!"

## Quick Start

### 1. Install Requirements

```bash
pip install -r requirements.txt
```

### 2. Set OpenAI API Key

```bash
export OPENAI_API_KEY='your-api-key-here'
```

### 3. Run Buzz

**Interactive Terminal Mode:**
```bash
python buzz.py
```

**Web Interface:**
```bash
python buzz_web.py
```
Then open: http://localhost:5000

**Telegram Bot:**
```bash
# Set Telegram bot token
export TELEGRAM_BOT_TOKEN='your-bot-token'
python buzz_telegram.py
```

## Usage Examples

### Terminal Mode

```
You: How do I test for Varroa mites?

Buzz: There are three main methods for testing Varroa mite levels:

1. **Alcohol Wash (Most Accurate)**
   - Collect 300 bees from brood frame
   - Shake in jar with rubbing alcohol
   - Count mites that fall off
   - Calculate percentage

2. **Sugar Shake (Non-Lethal)**
   - Same process but use powdered sugar
   - Bees survive and return to hive
   - Slightly less accurate

3. **Drone Brood Inspection**
   - Uncap drone cells
   - Count mites on pupae
   - Also reduces mite population

Thresholds:
- <1%: Low, monitor monthly
- 1-2%: Moderate, test biweekly
- 2-3%: High, treat within 2 weeks
- >3%: Critical, treat immediately

Test minimum 3x per year: early spring, late summer (CRITICAL), and fall.

Would you like details on any specific method?
```

```
You: Who won the Super Bowl?

Buzz: I'm not sure how that relates to bees. Ask me about beekeeping instead!
```

```
You: What's the weather like?

Buzz: I can't check current weather, but I can tell you how weather impacts your bees!

Weather considerations for beekeeping:
- **Temperature:** Bees fly when 50°F+. Inspections best 60-80°F.
- **Rain:** Reduces foraging, bees stay home.
- **Wind:** Makes bees defensive, avoid inspections on windy days.
- **Cold snaps:** Check food stores, may need emergency feeding.
- **Heat waves:** Ensure water source, bees may beard outside hive.

What weather situation are you dealing with?
```

## Commands

**Terminal Mode:**
- `/reset` - Clear conversation history
- `/save <filename>` - Save conversation to file
- `/quit` - Exit

## Files

- `buzz.py` - Core chatbot (terminal mode)
- `buzz_web.py` - Web interface
- `buzz_telegram.py` - Telegram bot
- `requirements.txt` - Python dependencies

## Knowledge Base

Buzz has access to comprehensive beekeeping knowledge including:

**Threat Detection:**
- Varroa mites (comprehensive)
- Diseases (Foulbrood, Nosema, etc.)
- Pests (Small Hive Beetle, Wax Moths)
- Environmental threats

**Health Assessment:**
- Brood pattern analysis (solid vs spotty)
- Queen performance indicators
- Population assessment
- Food store requirements

**Seasonal Management:**
- Spring: Buildup, swarm prevention
- Summer: Space management, Varroa testing
- Fall: Critical Varroa test, winter prep
- Winter: Minimal intervention, emergency feeding

**First-Year Guidance:**
- Equipment selection
- Colony installation
- Feeding requirements
- Inspection techniques
- DO NOT harvest honey year 1

**Harvest:**
- Readiness assessment (70-80% capped)
- Winter store requirements
- Extraction methods
- Post-harvest management

## Configuration

Edit these in the code:

**buzz.py:**
- `model="gpt-4"` - Change to `gpt-3.5-turbo` for lower cost
- `temperature=0.7` - Adjust response creativity
- `max_tokens=1000` - Adjust response length

## Cost Estimates

**OpenAI API Usage:**
- GPT-4: ~$0.03-0.10 per conversation
- GPT-3.5-Turbo: ~$0.002-0.01 per conversation

## Future Enhancements

- [ ] Local model support (LLaMA, Mistral)
- [ ] Voice input/output
- [ ] Image recognition (identify bees, diseases)
- [ ] Integration with RoBee hardware
- [ ] Multi-language support
- [ ] Mobile app

## Copyright

© 2026 BeeKings. All Rights Reserved.

Built with Scout 🔭
