# ♻️ Eco-Label Vision: Smart Bin
AI-Powered Circular Economy Assistant

## 🌍 The Problem
"Wish-cycling" occurs when consumers throw non-recyclable items into recycling bins due to confusion over resin codes (1-7) and cleaning requirements. This contaminates waste streams and lowers global recycling rates.

## ✨ Our Solution
Eco-Label Vision is a Computer Vision "Smart Bin" assistant that identifies waste in real-time and provides instant, localized disposal instructions to ensure a pure recycling stream.

### 🚀 Key Features
* AI Visual Scanner: Real-time identification of Plastic, Metal, Paper, and Glass using TensorFlow.js.
* Resin Code Logic: Specialized handling for plastics (PETE, HDPE, etc.) to identify high-value recyclables.
* Dynamic Instructions: Live "Expert Tips" (e.g., Wash & Dry, Bottle Cap Removal) to prevent batch contamination.
* Impact Gamification: A point-based reward system with ranks from Seedling to Master Recycler to nudge sustainable behavior.

## 🛠️ Tech Stack
* Language: Python 3.x
* Framework: Streamlit
* AI Model: Teachable Machine (Image Classification)
* Frontend: HTML/JavaScript (Webcam Integration)

## 📊 Scoring Logic (Circular Economy Model)
Our system weights points based on material circularity:
* Metal (15 pts): Infinitely recyclable; highest energy savings.
* Plastic (10 pts): High-value but requires manual resin-code verification.
* Paper/Glass (5 pts): Essential recycling streams with specific cleaning needs.

## 📦 Installation & Setup
1. Clone this repository:
   ```bash
   git clone https://github.com/gayatrigokhale-alt/eco-label-smart-bin