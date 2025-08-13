<div align="center">

# 🦖 Chrome Dino AI

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Stable-Baselines3](https://img.shields.io/badge/RL-Stable--Baselines3-orange)](https://github.com/DLR-RM/stable-baselines3)
[![Gymnasium](https://img.shields.io/badge/Env-Gymnasium-purple)](https://gymnasium.farama.org/)

**An AI agent that learns to play the classic Chrome Dino game autonomously using Reinforcement Learning.**

</div>

---

## 📖 Overview
This project implements a **Reinforcement Learning (RL)** approach to teach an AI agent to play the **offline Chrome Dino game** without any hardcoded logic.  
The agent learns through **trial and error**, observing the game state and deciding when to jump or duck to avoid obstacles.

---

## ✨ Features
- 🎯 **Custom Gymnasium Environment** for the Dino game  
- 🤖 Trains with **DQN** or **PPO** algorithms from Stable-Baselines3  
- 💾 Save and load trained models  
- ⚡ Adjustable game speed and difficulty  
- 🛠️ Modular and easy-to-extend code

---

## 📂 Project Structure
```
ChromeDinoAI/
│── assets/              # Game sprites & images
│── dino_env.py          # Custom Gymnasium environment
│── train.py             # Train the AI agent
│── play.py              # Play the game using a trained model
│── models/              # Saved models
│── requirements.txt     # Dependencies
│── README.md            # Documentation
```

---

## ⚙️ Installation

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/your-username/ChromeDinoAI.git
cd ChromeDinoAI
```

### 2️⃣ Create a Virtual Environment & Install Dependencies
```bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows

pip install -r requirements.txt
```

### 3️⃣ (Optional) Install Extra Dependencies for Training
```bash
pip install stable-baselines3[extra] gymnasium
```

---

## 🏋️ Training the Agent
To train the AI agent from scratch:
```bash
python train.py
```
The trained model will be stored in the `models/` folder.

---

## 🎮 Play the Game
Run the trained model:
```bash
python play.py
```

---

## 📊 Results
After sufficient training (~100k+ timesteps), the AI:
- 🚀 Reacts instantly to obstacles  
- 🏆 Achieves high scores consistently  
- 📈 Adapts to increasing game speed

*(Add your gameplay GIF or screenshot here)*  
Example:  
![Demo GIF](demo.gif)

---

## 🤝 Contributing
Contributions are welcome!  
1. Fork the repo  
2. Create a branch (`feature/your-feature-name`)  
3. Commit your changes  
4. Open a Pull Request

---

## 📜 License
This project is licensed under the **MIT License**. See the [LICENSE](LICENSE) file for details.

---

## 📬 Contact
**Author:** Your Name  
**GitHub:** [@your-username](https://github.com/your-username)  
**Email:** your.email@example.com
