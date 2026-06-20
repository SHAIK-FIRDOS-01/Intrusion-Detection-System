import React, { useState, useEffect, useRef } from "react";
import axios from "axios";
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend
} from "chart.js";
import { Bar } from "react-chartjs-2";
import "./App.css";

ChartJS.register(CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend);

function App() {
  const [isRunning, setIsRunning] = useState(false);
  const [resultLog, setResultLog] = useState([]);
  const [frequencyMap, setFrequencyMap] = useState({});
  const [startTime, setStartTime] = useState("");
  const [stopTime, setStopTime] = useState("");
  const [theme, setTheme] = useState("dark");
  const intervalRef = useRef(null);

  const toggleTheme = () => {
    setTheme(prev => (prev === "dark" ? "light" : "dark"));
  };

  const resetData = () => {
    setResultLog([]);
    setFrequencyMap({});
    setStartTime("");
    setStopTime("");
  };

  const generateRandomPacket = () => {
    return {
      packet_size: Math.floor(Math.random() * (1500 - 64 + 1)) + 64,
      protocol: [6, 17][Math.floor(Math.random() * 2)],
      src_port: Math.floor(Math.random() * 65535) + 1,
      dst_port: Math.floor(Math.random() * 65535) + 1,
      src_ip: `192.168.1.${Math.floor(Math.random() * 255)}`,
      dst_ip: `192.168.1.${Math.floor(Math.random() * 255)}`
    };
  };

  const fetchPrediction = async () => {
    const packet = generateRandomPacket();
    try {
      const response = await axios.post("http://127.0.0.1:5000/predict", {
        packet_size: packet.packet_size,
        protocol: packet.protocol,
        src_port: packet.src_port,
        dst_port: packet.dst_port
      });

      const prediction = response.data.prediction;

      const logEntry = {
        timestamp: new Date().toLocaleTimeString(),
        ...packet,
        prediction
      };

      setResultLog((prev) =>
        [logEntry, ...prev.slice(0, 199)]
      );

      setFrequencyMap((prev) => {
        const key = prediction;
        return {
          ...prev,
          [key]: (prev[key] || 0) + 1
        };
      });
    } catch (error) {
      console.error("Prediction failed:", error);
    }
  };

  useEffect(() => {
    if (isRunning) {
      setStartTime(new Date().toLocaleTimeString());
      intervalRef.current = setInterval(fetchPrediction, 1500);
    } else {
      setStopTime(new Date().toLocaleTimeString());
      clearInterval(intervalRef.current);
    }
    return () => clearInterval(intervalRef.current);
  }, [isRunning]);

  const chartData = {
    labels: ["Normal Traffic", "Denial of Service (DoS)", "SQL Injection Attack"],
    datasets: [
      {
        label: "Attack Frequency",
        data: [
          frequencyMap["Normal Traffic"] || 0,
          frequencyMap["Denial of Service (DoS)"] || 0,
          frequencyMap["SQL Injection Attack"] || 0
        ],
        backgroundColor: ["#43a047", "#e53935", "#fb8c00"]
      }
    ]
  };

  const chartOptions = {
    plugins: {
      legend: {
        labels: {
          color: theme === "dark" ? "#fff" : "#111"
        }
      }
    },
    scales: {
      x: {
        ticks: { color: theme === "dark" ? "#fff" : "#111" }
      },
      y: {
        ticks: { color: theme === "dark" ? "#fff" : "#111", stepSize: 25, beginAtZero: true, max: 200 }
      }
    }
  };

  return (
    <div className={`container ${theme}`}>
      <div className="header">
  <h1 className="title">Intrusion Detection System</h1>
  <button onClick={toggleTheme} className="btn theme-toggle" aria-label="Toggle Theme">
    {theme === "dark" ? (
      <svg width="24" height="24" fill="#f5f5f5" viewBox="0 0 24 24">
        <path d="M21.64 13.65A9 9 0 0 1 10.35 2.36 9 9 0 1 0 21.64 13.65z"></path>
      </svg>
    ) : (
      <svg width="24" height="24" fill="#ffb300" viewBox="0 0 24 24">
        <circle cx="12" cy="12" r="5"></circle>
        <g stroke="#ffb300" strokeWidth="2">
          <line x1="12" y1="1" x2="12" y2="3" />
          <line x1="12" y1="21" x2="12" y2="23" />
          <line x1="4.22" y1="4.22" x2="5.64" y2="5.64" />
          <line x1="18.36" y1="18.36" x2="19.78" y2="19.78" />
          <line x1="1" y1="12" x2="3" y2="12" />
          <line x1="21" y1="12" x2="23" y2="12" />
          <line x1="4.22" y1="19.78" x2="5.64" y2="18.36" />
          <line x1="18.36" y1="5.64" x2="19.78" y2="4.22" />
        </g>
      </svg>
    )}
  </button>
</div>


      <div className="top-section">
        <div className="left-panel">
          <div className="chart-card">
            <h2>Live Traffic Overview</h2>
            <Bar data={chartData} options={chartOptions} />
          </div>
        </div>

        <div className="right-panel">
          <div className="controls-card">
            <button onClick={() => setIsRunning(true)} className="btn start">Start</button>
            <button onClick={() => setIsRunning(false)} className="btn stop">Stop</button>
            <button onClick={resetData} className="btn reset">Reset</button>
          </div>
          <div className="summary-card">
            <h2>Summary Statistics</h2>
            <p>Start Time: {startTime || "--"}</p>
            <p>Stop Time: {isRunning ? "Running..." : stopTime || "--"}</p>
            <p>Total Packets: {resultLog.length}</p>
          </div>
        </div>
      </div>

      <div className="middle-section">
        <div className="left-panel">
          <div className="table-card">
            <h2>Prediction Log</h2>
            <div className="scroll-table">
              <table>
                <thead>
                  <tr>
                    <th>Time</th>
                    <th>Src IP</th>
                    <th>Dst IP</th>
                    <th>Prediction</th>
                  </tr>
                </thead>
                <tbody>
                  {resultLog.map((log, idx) => (
                    <tr key={idx}>
                      <td>{log.timestamp}</td>
                      <td>{log.src_ip}</td>
                      <td>{log.dst_ip}</td>
                      <td>{log.prediction}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>

        <div className="right-panel">
          <div className="table-card">
            <h2>Attack Frequency Analysis</h2>
            <div className="scroll-table">
              <table>
                <thead>
                  <tr>
                    <th>Prediction</th>
                    <th>Count</th>
                  </tr>
                </thead>
                <tbody>
                  {Object.entries(frequencyMap).map(([prediction, count], idx) => (
                    <tr key={idx}>
                      <td>{prediction}</td>
                      <td>{count}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default App;
