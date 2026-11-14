# Hey, I'm Mithun 👋

**`kagernist`** on most platforms | Building vision systems, embedded devices, and ML-powered apps

🎓 B.E. Computer Science @ Loyola-ICAM College of Engineering and Technology, Chennai (2026)  
🏭 Intern, Assembly Maintenance (Vision Systems) @ Škoda Auto Volkswagen India, Pune (PM Internship Scheme)  
🔧 Working on shop-floor vision inspection, embedded test devices, and real-time ML systems

---

## 🏭 Industry Work: Škoda Auto Volkswagen India

### ⭐ Horn Detection & Tone Classifier
**Embedded audio inspection device for the assembly line**  
A low-cost device that listens for a car's horn at end-of-line testing and classifies it as **single-tone or dual-tone** in real time. I prototyped the detection logic in Python, then ported it to C/C++ firmware on an ESP32.

🛠️ **Tech:** Python • C/C++ • ESP32 • I2S MEMS Microphone • Audio Signal Processing  
✨ **Highlights:**
- Python prototype → embedded C/C++ port running standalone on an ESP32
- I2S MEMS mic input with instant LED result (blue = single tone, green = dual tone)
- ~₹1,300 in hardware vs. a ₹1L+ PLC-integrated alternative
- Field-tested in the plant's test area
- Demoed to Škoda leadership from the Czech headquarters and acknowledged by the global head of production

> 🔒 Internal company project, so the source isn't public

### Also shipped at the plant
- **EMS-HANGER:** Offline Raspberry Pi 5 appliance with its own Wi-Fi hotspot and a QR-code checklist web app. It digitizes the paper patrolling check sheet for 114 hangers, with ~30 technician accounts and an admin panel for reviewing logs and NOK follow-ups
- **Wheel Vision System rebuild:** Re-architecting a YOLO-based wheel cap / anti-theft bolt / logo inspection system so it generalizes to new models and rim types, with a usable operator UI (500+ annotated images)
- **Engine Compartment vision fix:** Traced a ~50% false-NOK rate to two root causes (early sensor trigger on SUVs, sticker cut-off on notchbacks) and fixed the trigger timing

---

## 🚀 Featured Projects

### [Verbatim](https://github.com/mithunscodes/verbatim)
**Plain-Language Crypto Wallet with an Onchain Security Vault** · Built at ETHGlobal Mumbai 2026  
Type what you want to do, like *"swap 20 USDC to ETH and send half to alice.eth"*, and Verbatim turns it into a transaction. It was inspired by the Bybit hack, where signers approved something different from what they saw. So the AI can only *propose* a transaction, and a rules-enforcing vault contract decides onchain whether it runs.

🛠️ **Tech:** Smart Contracts • ENS v2 • 0G Compute • Uniswap • AI Intent Parsing  
✨ **Highlights:**
- Natural language → transaction pipeline: the AI formats and simulates but never executes
- Onchain vault rules: daily spend limits, and transfers only to saved ENS contacts
- 2-day timelock on new contacts, so a compromised session can't instantly whitelist an attacker
- ENS v2 role-based permissions and subnames for contact identity
- Swaps routed through Uniswap, plus AI-generated images minted as NFTs using 0G compute
- Live attack-comparison demo: the same exploit against a normal wallet vs. against Verbatim

---

### [SecureNet AI](https://github.com/mithunscodes/securenet-ai)
**Real-Time Network Intrusion Detection System**  
A full-stack cybersecurity monitoring platform that uses a CNN-LSTM hybrid neural network to detect 6 types of network attacks in real time with 97.41% accuracy.

🛠️ **Tech:** Python • Flask • TensorFlow • React • WebSockets • SQLite  
✨ **Highlights:**
- Trained on 2.83M network flows from the CIC-IDS-2017 dataset
- Real-time dashboard with live attack visualization
- Automated SMTP alerting for critical threats
- Processes 78 network flow features per prediction

---

### [KagerFlix](https://github.com/mithunscodes/kagerflix)
**Adaptive Video Streaming Platform**  
A Netflix-style streaming platform with an automated FFmpeg transcoding pipeline for multi-bitrate HLS delivery.

🛠️ **Tech:** Python • Flask • FFmpeg • AWS S3 • SQLite • HLS  
✨ **Highlights:**
- Multi-bitrate adaptive streaming (360p–1080p)
- REST API architecture
- Cloud storage integration with AWS S3
- Automated transcoding workflow

---

### [InsightSQL](https://github.com/mithunscodes/InsightSQL)
**Sales Analytics Dashboard**  
A performance-optimized analytics platform with live SQL query monitoring and interactive visualizations.

🛠️ **Tech:** Python • Flask • MySQL • Chart.js • Railway  
✨ **Highlights:**
- Normalized 4-table relational schema with JOINs
- Real-time query performance tracking (millisecond precision)
- Interactive dashboard with Chart.js
- Deployed on Railway

---

## 🏁 Hackathons
ETHGlobal Mumbai 2026 (Verbatim) • ETHGlobal Unite DeFi 2025 (Cross-Chain Swap dApp)

---

## 🛠️ Tech Stack

**Languages**  
![Python](https://img.shields.io/badge/-Python-3776AB?style=flat&logo=python&logoColor=white)
![C++](https://img.shields.io/badge/-C%2B%2B-00599C?style=flat&logo=cplusplus&logoColor=white)
![JavaScript](https://img.shields.io/badge/-JavaScript-F7DF1E?style=flat&logo=javascript&logoColor=black)
![SQL](https://img.shields.io/badge/-SQL-4479A1?style=flat&logo=mysql&logoColor=white)
![HTML5](https://img.shields.io/badge/-HTML5-E34F26?style=flat&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/-CSS3-1572B6?style=flat&logo=css3&logoColor=white)

**Frameworks & Libraries**  
![Flask](https://img.shields.io/badge/-Flask-000000?style=flat&logo=flask&logoColor=white)
![React](https://img.shields.io/badge/-React-61DAFB?style=flat&logo=react&logoColor=black)
![TensorFlow](https://img.shields.io/badge/-TensorFlow-FF6F00?style=flat&logo=tensorflow&logoColor=white)
![scikit-learn](https://img.shields.io/badge/-scikit--learn-F7931E?style=flat&logo=scikit-learn&logoColor=white)
![YOLO](https://img.shields.io/badge/-YOLO-111F68?style=flat)

**Embedded & Hardware**  
![ESP32](https://img.shields.io/badge/-ESP32-E7352C?style=flat&logo=espressif&logoColor=white)
![Raspberry Pi](https://img.shields.io/badge/-Raspberry%20Pi-A22846?style=flat&logo=raspberrypi&logoColor=white)
![Arduino](https://img.shields.io/badge/-Arduino-00878F?style=flat&logo=arduino&logoColor=white)

**Tools & Platforms**  
![Docker](https://img.shields.io/badge/-Docker-2496ED?style=flat&logo=docker&logoColor=white)
![AWS](https://img.shields.io/badge/-AWS-232F3E?style=flat&logo=amazon-aws&logoColor=white)
![Git](https://img.shields.io/badge/-Git-F05032?style=flat&logo=git&logoColor=white)
![Linux](https://img.shields.io/badge/-Linux-FCC624?style=flat&logo=linux&logoColor=black)
![Postman](https://img.shields.io/badge/-Postman-FF6C37?style=flat&logo=postman&logoColor=white)

**Specializations**  
Machine Vision • Embedded Systems • Real-time Systems • Industrial Automation • Machine Learning • Network Security

---

## 🔗 Connect

[![Portfolio](https://img.shields.io/badge/-Portfolio-000000?style=flat&logo=vercel&logoColor=white)](https://mithunsavio.vercel.app)
[![LinkedIn](https://img.shields.io/badge/-LinkedIn-0A66C2?style=flat&logo=linkedin&logoColor=white)](https://linkedin.com/in/mithun-savio-816524282)
[![Email](https://img.shields.io/badge/-Email-EA4335?style=flat&logo=gmail&logoColor=white)](mailto:mithunsavio@gmail.com)
