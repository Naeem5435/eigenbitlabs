"""Public copy for the portfolio. Each example includes a real project figure."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Project:
    slug: str
    title: str
    group: str
    category: str
    image: str
    summary: str
    stack: str
    metric: str
    metric_description: str
    question: str
    approach: str
    figure: str
    size: tuple[int, int]
    caption: str
    finding: str
    details: str
    repo: str = ''

projects = [
    Project(
        'radio-signal-classifier', 'Radio signal classifier', 'ai', 'Machine learning', 'radio',
        'A neural network that recognizes eight modulation types from raw radio samples.',
        'Python, PyTorch, scikit-learn',
        '97.5%', 'Accuracy on synthetic signals at 10 to 20 dB',
        'Can a model learn to recognize a signal without handpicked features?',
        'I built a small 1D convolutional network that reads 256 pairs of in-phase and quadrature (I/Q) samples at a time. For comparison, I trained a second classifier using handpicked signal features and gradient boosting. Both methods saw the same test signals.',
        'radio-accuracy.png', (1040, 598),
        'Accuracy across noise levels. The teal line tracks the neural network and the dashed line tracks the feature-based classifier.',
        'How noise affects accuracy',
        'At 10 to 20 dB, the neural network reached 97.5% accuracy and the feature-based classifier reached 83%. Over the full range from −10 to 20 dB, the network scored 77.3% against 56%. The test set contained 25,600 synthetic examples. These results do not measure performance on real radio recordings.',
        'radio-signal-classifier'
    ),
    Project(
        'docchat', 'DocChat', 'ai', 'LLM applications', 'doc',
        'A local AI assistant that shows the source passage behind each answer.',
        'Python, FastAPI, Ollama, RAG',
        '74%', 'Correct page citations on 23 answerable questions',
        'How do you check an AI answer without uploading a private document?',
        'I built a chat app that reads PDF, Word, text and Markdown files on your computer. It combines exact word search for names and part numbers with a search for similar meanings. A local language model uses the matching passages to answer. Clicking a citation opens the original passage beside the chat.',
        'docchat.png', (1920, 1200),
        'DocChat answers a question about a pump seal and opens the cited maintenance instructions on page 3.',
        'A 29-question evaluation',
        'I tested the app on three documents using Llama 3.2 3B. For the 23 questions with known answers, search found the right page every time. Answers included the right facts 96% of the time and cited the right page 74% of the time. The assistant declined all six questions the documents could not answer.',
        'doc-chat'
    ),
    Project(
        'riscv-cpu', 'RISC-V CPU', 'digital', 'Digital design', 'cpu',
        'A 32-bit processor with single-cycle and five-stage pipeline designs.',
        'SystemVerilog, Icarus Verilog, Python',
        '20/20', 'Test programs passed on both cores in simulation',
        'How do you check that a pipeline gives the right answer?',
        'I built two versions of an RV32I processor using the same logic blocks. One completes each instruction in a single clock cycle. The other overlaps five stages of work. It passes results directly between stages, waits for loads when needed and clears instructions from the wrong path after a branch.',
        'riscv-pipeline.png', (2400, 1533),
        'The five-stage processor, from instruction fetch on the left to register write-back on the right.',
        'Checking against the reference model',
        'In simulation, I checked all 31 writable registers and the entire data memory against a Python reference model after each program. Both cores matched on all 20 programs. The pipeline took 1.18 to 1.49 cycles per instruction. Clock speed on physical hardware remains untested.',
        'riscv-cpu'
    ),
    Project(
        'greenhouse-monitor', 'Greenhouse monitor', 'embedded', 'Embedded systems', 'plant',
        'A sensor network that controls irrigation, airflow and lighting in a greenhouse.',
        'C, STM32 HAL, ESP8266, Arduino, Blynk',
        '42/42', 'Parser unit tests passed on a computer',
        'What should the greenhouse do when a sensor link goes quiet?',
        'An ESP8266 reads temperature, humidity, soil moisture and light. It sends readings to a phone through Blynk and sends a message to the STM32 every two seconds. The STM32 updates its screen and switches three relays. If six seconds pass without valid data, it turns all outputs off.',
        'greenhouse-screen.png', (2388, 1104),
        'Three screen states drawn from the firmware layout. The final screen shows the loss of the serial link.',
        'Testing the serial link',
        'The STM32 firmware builds with Arm GCC. I tested the code that checks messages from the ESP8266 with 42 unit tests on a computer. The screen previews show how the firmware displays status. Full hardware testing is a separate step.',
        'greenhouse-monitor'
    ),
    Project(
        'charger-and-motor-controller', 'Charger and motor controller', 'embedded', 'PCB design', 'board',
        'Two circuit board prototypes for charging a 12 V battery and controlling a DC motor.',
        'Altium Designer, Proteus, ATmega328P, 555 timer',
        '20–84%', 'Motor duty cycle range in simulation',
        'How do two different circuits control power?',
        'For the battery charger, I used an ATmega328P to switch off a relay when a 12 V battery reaches full charge. I transferred the layout onto copper and etched the board at home. For the motor controller, I used a 555 timer to vary the pulse width as the speed knob turns. Switches control the direction.',
        'pcb-boards.png', (1908, 1736),
        'Charger layout and 3D model above, toner transfer on copper and motor controller layout below.',
        'Simulation and layout checks',
        'In Proteus, the motor control knob varied the fraction of time the output stayed on from 20% to 84%. The charger simulation also showed the relay cutting off at full charge. The motor controller layout passed Altium’s design rule check with no errors.'
    )
]

services = [
    ('Machine learning and LLMs', 'I train and evaluate models on your data, build document assistants that cite their sources, and develop reinforcement learning agents in simulation.', 'Python, PyTorch, scikit-learn, Ollama', 1),
    ('Embedded systems and IoT', 'I write firmware for sensors and controllers, connect devices over Wi-Fi or MQTT, and build dashboards to monitor readings.', 'C, C++, FreeRTOS, ESP32, Arduino, Raspberry Pi', 3),
    ('PCB and electronics design', 'I design schematics and board layouts for sensor and control systems, simulate the circuits and check the layout against design rules.', 'Altium Designer, Proteus', 4),
    ('Digital design and FPGA', 'I design digital logic and state machines, then verify them in simulation with self-checking testbenches before FPGA testing.', 'Verilog, SystemVerilog, UVM, RISC-V', 2),
    ('Wireless and signal processing', 'I simulate wireless links, apply machine learning to signal data and compare results with established methods or published research.', 'MATLAB, Python, 5G and 6G research', 0),
    ('Technical documentation', 'I turn code and experimental results into setup guides, technical reports and research summaries that explain what was tested and where the limits are.', 'Technical reports, white papers, handover guides', None)
]
