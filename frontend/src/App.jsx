import './App.css'

import { useState } from 'react'
function App() {
  const [activeMenu, setActiveMenu] = useState('Dashboard')
  const [dateRange, setDateRange] = useState('Last 7 Days')
  const dashboardStats = {
  'Last 7 Days': {
    sessions: 24,
    focus: '18.5 hrs',
    switches: 136
  },
  'Last 30 Days': {
    sessions: 96,
    focus: '74 hrs',
    switches: 420
  },
  'Last 90 Days': {
    sessions: 280,
    focus: '215 hrs',
    switches: 1150
  }
}
  return (
    <div className="dashboard">

      {/* Sidebar */}
      <aside className="sidebar">
        <h2>⚡ CogniStream</h2>

        <p className="menu-title">WORKSPACE</p>
        <div
  className={`menu ${activeMenu === 'Dashboard' ? 'active' : ''}`}
  onClick={() => setActiveMenu('Dashboard')}
>
  ▦ Dashboard
</div>

<div
  className={`menu ${activeMenu === 'Flow Analytics' ? 'active' : ''}`}
  onClick={() => setActiveMenu('Flow Analytics')}
>
  ● Flow Analytics
</div>

<div
  className={`menu ${activeMenu === 'Context Switching' ? 'active' : ''}`}
  onClick={() => setActiveMenu('Context Switching')}
>
  ⇄ Context Switching
</div>

<div
  className={`menu ${activeMenu === 'Cognitive Load' ? 'active' : ''}`}
  onClick={() => setActiveMenu('Cognitive Load')}
>
  ◆ Cognitive Load
</div>

<div
  className={`menu ${activeMenu === 'Activity History' ? 'active' : ''}`}
  onClick={() => setActiveMenu('Activity History')}
>
  ◷ Activity History
</div>

        <div className="profile">
          <div className="avatar">K</div>
          <div>
            <strong>Developer</strong>
            <small>Frontend Team</small>
          </div>
        </div>
      </aside>

      {/* Main Content */}
      <main className="main-content">

       {activeMenu === 'Dashboard' ? (
  <>
        <header className="topbar">
          <div>
            <h1>Dashboard Overview</h1>
            <p>Track your productivity, focus time, and developer workflow insights.</p>
          </div>
   <select
  className="date-button"
  value={dateRange}
  onChange={(e) => setDateRange(e.target.value)}
>
  <option>Last 7 Days</option>
  <option>Last 30 Days</option>
  <option>Last 90 Days</option>
</select>
        </header>

        {/* Statistics */}
        <section className="stats-grid">

          <div className="stat-card">
            <span>Flow Sessions</span>
           <h2>{dashboardStats[dateRange].sessions}</h2>
            <small>↑ 12% from last week</small>
          </div>

          <div className="stat-card">
            <span>Focus Time</span>
            <h2>{dashboardStats[dateRange].focus}</h2>
            <small>↑ 8% from last week</small>
          </div>

          <div className="stat-card">
            <span>Context Switches</span>
            <h2>{dashboardStats[dateRange].switches}</h2>
            <small>↓ 5% from last week</small>
          </div>

          <div className="stat-card">
            <span>Avg. Cognitive Load</span>
            <h2>Medium</h2>
            <small>Estimated indicator</small>
          </div>

        </section>

        {/* Analytics */}
        <section className="analytics-grid">

          <div className="panel">
            <h3>Weekly Activity</h3>
            <p>Developer focus hours</p>

            <div className="weekly-chart">
  <div className="chart-bar">
    <span style={{ height: "45%" }}></span>
    <small>Mon</small>
  </div>

  <div className="chart-bar">
    <span style={{ height: "75%" }}></span>
    <small>Tue</small>
  </div>

  <div className="chart-bar">
    <span style={{ height: "60%" }}></span>
    <small>Wed</small>
  </div>

  <div className="chart-bar">
    <span style={{ height: "90%" }}></span>
    <small>Thu</small>
  </div>

  <div className="chart-bar">
    <span style={{ height: "65%" }}></span>
    <small>Fri</small>
  </div>

  <div className="chart-bar">
    <span style={{ height: "80%" }}></span>
    <small>Sat</small>
  </div>

  <div className="chart-bar">
    <span style={{ height: "50%" }}></span>
    <small>Sun</small>
  </div>
</div>
              </div>

          <div className="panel">
            <h3>Workflow Insights</h3>
            <p>Current activity indicators</p>

            <div className="insight">
              <span>Flow State</span>
              <strong className="green">High</strong>
            </div>
            <div className="insight">
              <span>Context Switching</span>
              <strong className="yellow">Moderate</strong>
            </div>
            <div className="insight">
              <span>Cognitive Load</span>
              <strong className="blue">Medium</strong>
              </div>    
              <div className="insight">
  <span>Most Productive Day</span>
  <strong className="green">Thursday</strong>
</div>

<div className="insight">
  <span>Average Daily Focus</span>
  <strong className="blue">2.6 hrs</strong>
</div>

<div className="insight">
  <span>Workflow Interruptions</span>
  <strong className="yellow">12</strong>
</div>
            </div>
          

        </section>
        <section className="panel activity-panel">
  <h3>Recent Developer Activity</h3>
  <p>Latest workflow events</p>

  <table className="activity-table">
    <thead>
      <tr>
        <th>Activity</th>
        <th>Category</th>
        <th>Duration</th>
        <th>Status</th>
      </tr>
    </thead>

    <tbody>
      <tr>
        <td>Writing Code</td>
        <td>Development</td>
        <td>45 min</td>
        <td>Completed</td>
      </tr>

      <tr>
        <td>Debugging</td>
        <td>Problem Solving</td>
        <td>25 min</td>
        <td>Completed</td>
      </tr>

      <tr>
        <td>Code Review</td>
        <td>Review</td>
        <td>30 min</td>
        <td>In Progress</td>
      </tr>
    </tbody>
  </table>
</section>

        <footer>
          CogniStream © 2026 | Developer Flow Analytics
        </footer>
  </>
) : (
  <>
  
    <header className="topbar">
  <div>
    <h1>{activeMenu}</h1>
    <p>Explore your developer workflow insights.</p>
  </div>

  <div className="header-actions">
    <input
      type="text"
      placeholder="Search..."
      className="search-box"
    />
    <button className="notification-btn">🔔</button>
  </div>
</header>

    {activeMenu === 'Flow Analytics' && (
      <>
  <section className="stats-grid">
    <div className="stat-card">
      <span>Total Flow Sessions</span>
      <h2>24</h2>
    </div>
    <div className="stat-card">
      <span>Average Focus Time</span>
      <h2>42 min</h2>
    </div>
    <div className="stat-card">
      <span>Context Switches</span>
      <h2>12</h2>
    </div>
  </section>
  <section className="panel">
  <h2>Weekly Focus Time Trend</h2>
  <p>Estimated developer focus time by day</p>

  <div className="weekly-chart">
    {[
      { day: 'Mon', value: 50 },
      { day: 'Tue', value: 70 },
      { day: 'Wed', value: 60 },
      { day: 'Thu', value: 90 },
      { day: 'Fri', value: 75 },
      { day: 'Sat', value: 40 },
      { day: 'Sun', value: 65 }
    ].map((item) => (
      <div className="chart-bar" key={item.day}>
        <span style={{ height: `${item.value}%` }}></span>
        <small>{item.day}</small>
      </div>
    ))}
  </div>
</section>
</>
    )}


{activeMenu === 'Context Switching' && (
  <section className="stats-grid">
    <div className="stat-card">
      <span>Total Context Switches</span>
      <h2>12</h2>
    </div>
    <div className="stat-card">
      <span>Average Switches Per Day</span>
      <h2>4</h2>
    </div>
    <div className="stat-card">
      <span>Workflow Interruptions</span>
      <h2>8</h2>
    </div>
  </section>

)}
{activeMenu === 'Context Switching' && (
  <section className="panel">
    <h2>Daily Context Switching</h2>
    <p>Number of task switches per day</p>

    <div className="weekly-chart">
      {[
        { day: 'Mon', value: 40 },
        { day: 'Tue', value: 65 },
        { day: 'Wed', value: 50 },
        { day: 'Thu', value: 90 },
        { day: 'Fri', value: 70 },
        { day: 'Sat', value: 45 },
        { day: 'Sun', value: 60 }
      ].map((item) => (
        <div className="chart-bar" key={item.day}>
          <span style={{ height: `${item.value}%` }}></span>
          <small>{item.day}</small>
        </div>
      ))}
    </div>
  </section>
)}

{activeMenu === 'Cognitive Load' && (
  <>
    <section className="stats-grid">
      <div className="stat-card">
        <span>Average Cognitive Load</span>
        <h2>Medium</h2>
        <small>Estimated indicator</small>
      </div>

      <div className="stat-card">
        <span>High Load Periods</span>
        <h2>3</h2>
      </div>

      <div className="stat-card">
        <span>Focus Stability</span>
        <h2>75%</h2>
      </div>
    </section>

    <section className="panel load-panel">
      <h2>Cognitive Load Level</h2>
      <p>Estimated developer workflow load</p>

      <div className="load-bar">
        <div className="load-fill"></div>
      </div>

      <p className="load-label">Medium Load — 60%</p>
    </section>
  </>
)}


{activeMenu === 'Activity History' && (
  <section className="panel">
    <h2>Activity History</h2>

    <table className="activity-table">
      <thead>
        <tr>
          <th>Activity</th>
          <th>Duration</th>
          <th>Status</th>
        </tr>
      </thead>

      <tbody>
        <tr>
          <td>Writing Code</td>
          <td>45 min</td>
          <td><span className="status completed">Completed</span></td>
        </tr>

        <tr>
          <td>Debugging</td>
          <td>25 min</td>
          <td><span className="status completed">Completed</span></td>
        </tr>

        <tr>
          <td>Code Review</td>
          <td>30 min</td>
          <td><span className="status progress">In Progress</span></td>
        </tr>
      </tbody>
    </table>
  </section>
)}
{activeMenu === 'Flow Analytics' && (
  <>
    <section className="panel">
  <h2>Weekly Flow Sessions</h2>
  <div className="weekly-chart">
    {[
      { day: 'Mon', value: 40 },
      { day: 'Tue', value: 65 },
      { day: 'Wed', value: 50 },
      { day: 'Thu', value: 90 },
      { day: 'Fri', value: 70 },
      { day: 'Sat', value: 45 },
      { day: 'Sun', value: 60 }
    ].map((item) => (
      <div className="chart-bar" key={item.day}>
        <span style={{ height: `${item.value}%` }}></span>
        <small>{item.day}</small>
      </div>
    ))}
  </div>
  </section>

  </>
)}

    </>

)}

      </main>
    </div>
  )
}

export default App