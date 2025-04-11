# **MP3 Player PRD (Product Requirements Document)**

## **1. Overview**

The MP3 Player project is an initiative to design and implement a portable, programmable MP3 player with both a hardware and software focus. The project aims to leverage Micropython, O1, and Claude (where relevant) to create a robust Hardware Abstraction Layer (HAL) and system that will be progressively evolved through multiple “Marks” (stages of development). Each mark introduces new capabilities—beginning with a pure software simulation/emulation, all the way to a hardware implementation with enclosures, user interface (UI) improvements, and advanced features such as Bluetooth audio and sophisticated library management.

### **Vision**
- Provide a flexible, open-source, and modular MP3 player platform.
- Demonstrate the feasibility of developing a HAL-centric system in Micropython, suitable for both desktop emulation and various hardware targets.
- Offer a step-by-step evolution from minimal prototype to a polished, user-friendly player.

### **Guiding Principles**
1. **Modularity**: Each functional block (Audio, Storage, UI, Buttons, etc.) is abstracted so it can be easily replaced or upgraded.
2. **Incremental Development**: Each mark builds on the previous, ensuring that design choices are validated early.
3. **Simplicity & Maintainability**: Keep code, hardware design, and user interface straightforward to facilitate easy collaboration, debugging, and enhancements.
4. **Open Source**: Embrace an open licensing model so others can learn from, adapt, and contribute to the project.

---

## **2. Product Goals & Scope**

1. **Core Audio Playback**  
   - Able to decode and play MP3 files in real-time.
   - Basic playback controls (Play, Pause, Stop, Next, Previous).
   - Evolving from pure software playback (Mark 1) to hardware-based audio output (Mark 2+) and eventually Bluetooth audio streaming (Mark 3).

2. **Storage & File Handling**  
   - Initially use local file system for reading MP3 files (Mark 1).  
   - Migrate to reading from an SD card on real hardware (Mark 2).  
   - Potential future expansions include library management (metadata, tags) and network storage.

3. **User Interface & Input**  
   - Mark 1: Basic keyboard navigation in a software environment.  
   - Mark 2: Physical buttons for navigation, volume, and playback control.  
   - Mark 3–4: Additional UI improvements, possibly small graphics with LVGL or another library (if needed).  
   - Future expansions include more advanced hardware input (capacitive touch, jog wheels, or creative input methods).

4. **Enclosure & Form Factor**  
   - Mark 2 is a simple, breadboard-based prototype with minimal structure.  
   - Mark 4 focuses on a proper enclosure, refined user experience, improved hardware buttons.

5. **Scalability & Extensibility**  
   - Future support for advanced features (Bluetooth, new audio codecs, library management, firmware updates).

---

## **3. Target Audience**

1. **Hobbyists & Makers**  
   - Interested in an open-source, DIY MP3 player they can build on a breadboard and eventually enclose.
2. **Educational/Academic**  
   - Use as a reference for learning embedded system design (HAL, drivers, hardware/software integration).
3. **Developers**  
   - Those who want to experiment with Micropython and hardware integration, or extend the platform with new features (e.g., adding more advanced DSP or audio codecs).
4. **Open-Source Enthusiasts**  
   - People who want to collaborate on an evolving, modular product.

---

## **4. Key Product Features**

### **4.1 Audio Playback**

- **Playback Controls**:  
  - **Must Have**: Play, Pause, Stop, Next/Previous track, Volume Control.  
  - **Future**: Shuffle, repeat modes, track seek (fast forward/rewind).

- **Audio Format**:  
  - **Must Have**: MP3 support.  
  - **Future**: Potentially add WAV, FLAC, or AAC once the core system is stable.

- **Output**:  
  - **Mark 1**: Virtual audio (software emulation).  
  - **Mark 2**: Analog output through DAC or headphone jack.  
  - **Mark 3**: Bluetooth (BT) audio output.

### **4.2 Storage & File Management**

- **Mark 1**: Read from local file system on the development machine (simulated environment).  
- **Mark 2**: Load MP3 files from an SD card.  
- **Future**: 
  - Dynamically refresh library from the SD card.  
  - Potential metadata/ID3 tag reading and display.  
  - (Optional) Network-based streaming or updates.

### **4.3 UI & Controls**

- **Mark 1**: Keyboard input for navigation in a console-based application or minimal GUI.  
- **Mark 2**: Physical hardware buttons (play/pause, next, previous, volume up/down).  
- **Mark 3**: Optional small graphic display or at least an LED indication for status.  
- **Mark 4**: Full enclosure, refined button layout, potential advanced controls.  
- **Future**: Possibly incorporate capacitive touch buttons or a jog wheel.

### **4.4 Enclosure & Ergonomics**

- **Mark 2**: No enclosure, breadboard prototype.  
- **Mark 4**: 3D-printed or otherwise fabricated enclosure with panel-mount jacks, integrated battery if relevant, improved UX.  

### **4.5 Library Management (Future)**

- Basic track listing from local storage.  
- Potentially support playlists, searching by metadata, scanning ID3 tags, etc.  
- Possibly integrate with a small database or indexing system to handle large libraries.

---

## **5. Constraints**

1. **Hardware Constraints**  
   - Limited CPU and memory resources, especially when moving to microcontrollers.  
   - Audio decoding must run in real time on hardware with minimal overhead.

2. **Micropython Environment**  
   - Memory management constraints typical of MicroPython.  
   - High-level language approach could affect performance of audio decoding.  
   - Must ensure the HAL design is efficient and modular to accommodate these constraints.

3. **Project Timeline & Complexity**  
   - Each mark must be completed to a working baseline before moving to the next.  
   - Keep each milestone small, deliverable, and demonstrable.

---

## **6. Success Metrics**

- **Functional Completion of Each Mark**  
  - Mark 1: Ability to play an MP3 file in a software-simulated environment, respond to keyboard input.  
  - Mark 2: Physical device on a breadboard playing audio from SD card, responding to hardware buttons.  
  - Mark 3: Successful Bluetooth audio output with stable playback.  
  - Mark 4: Fully enclosed device with polished UI/UX.

- **Performance Metrics**  
  - Audio playback: minimal dropouts, stutters, or decoding errors.  
  - Resource usage: can run within the memory/CPU constraints of a selected microcontroller.  
  - Latency: e.g., acceptable “button to action” response times.

- **User Satisfaction**  
  - Ease of building for hobbyists (documentation, clarity).  
  - Positive community feedback, pull requests, and forks if open-sourced.

---

## **7. Roadmap & Milestones**

Below is a high-level view of how we’ll sequence the marks.

### **Mark 1: Software Implementation**
1. **Software HAL**  
   - Define audio, storage, UI, and button interfaces in Micropython, O1, Claude-based design approach.  
   - Provide software “driver” implementations that emulate device behavior.
2. **Basic Playback**  
   - MP3 decoding in software, console-based UI for keyboard controls.
3. **Prototype Validation**  
   - Confirm end-to-end flow: from reading file → decoding → “playing” through a software or OS-level audio pipeline.

### **Mark 2: Hardware Implementation (Breadboard)**
1. **Microcontroller & HAL**  
   - Implement driver layer for hardware audio out, SD card storage, physical buttons.
2. **Prototype Assembly**  
   - Breadboard with microcontroller, SD card module, minimal amplifier or DAC for audio output, push buttons.
3. **Verification**  
   - Play MP3 from SD card, test hardware button controls, measure performance.

### **Mark 3: Bluetooth Audio**
1. **BT Hardware Integration**  
   - Add or enable Bluetooth module (e.g., built-in or external) for audio streaming.
2. **UI & Controls Enhancement**  
   - Possibly refine UI to handle pairing, status messages, etc.
3. **Performance Optimization**  
   - Ensure stable, drop-out-free streaming over Bluetooth.

### **Mark 4: Enclosure & User Experience**
1. **Physical Enclosure**  
   - Custom or off-the-shelf enclosure, improved aesthetics, better ergonomics.  
   - Possibly incorporate a small screen or LED indicators.
2. **Hardware Button Upgrades**  
   - Refined layout, tactile feedback, or advanced options like capacitive sensors.
3. **Final Integrations**  
   - Ensure project is stable and user-friendly.  
   - Documentation and thorough user guide.

### **Future Enhancements**
- **Advanced Library Management**: Playlists, ID3 parsing, searching by metadata.  
- **UX Refinements**: Possibly a larger display, rotary encoder, touch control, or custom UI library.  
- **Extended Audio Formats**: WAV, FLAC, or streaming services integration.  
- **Power Management**: Internal battery with charging circuit.  

---

## **8. Risks & Mitigations**

1. **Complexity of Audio Decoding in Micropython**  
   - **Mitigation**: Evaluate existing MP3-decoding libraries or use hardware-accelerated decode. Keep software fallback where feasible.
2. **Hardware Sourcing & Compatibility**  
   - **Mitigation**: Choose well-documented modules and microcontrollers with robust community support.
3. **Bluetooth Integration**  
   - **Mitigation**: Use proven BT modules or stacks with existing Micropython support. Test thoroughly for stutter or dropouts.
4. **User Experience Gaps**  
   - **Mitigation**: Focus on iterative testing at each mark. Gather feedback to refine the interface and controls.

---

## **9. Documentation & Collaboration**

- **Documentation**: Each mark will come with a README or wiki page explaining build instructions, hardware schematics (if applicable), code overviews, and usage instructions.  
- **Community Engagement**: Encourage external testing, feedback, pull requests, and contributions to the codebase.
- **Version Control**: Use Git/GitHub for code, hardware design files, issues tracking, and PR reviews.

---

## **10. Conclusion**

The MP3 Player project will deliver a flexible and educational platform that merges software simulation with progressively more advanced hardware. By adhering to this PRD, we ensure each mark is a tangible milestone, enabling incremental design validation and frequent demonstration of progress. After we finalize this PRD, we will proceed with a detailed hardware and software architecture plan, followed by a more granular roadmap that includes timelines, resource allocation, and technical design documents.