
import { useState } from 'react'
import './App.css'

const activities = [
  { tool: 'VS', name: 'Visual Studio Code', event: 'Coding session', time: '09:00 AM', duration: '45 min', type: 'coding' },
  { tool: 'GH', name: 'GitHub', event: 'Repository commit', time: '09:48 AM', duration: '5 min', type: 'commit' },
  { tool: 'SL', name: 'Slack', event: 'Team message', time: '10:02 AM', duration: '3 min', type: 'message' },
  { tool: 'VS', name: 'Visual Studio Code', event: 'Coding session', time: '10:08 AM', duration: '32 min', type: 'coding' },
  { tool: 'JR', name: 'Jira', event: 'Task update', time: '10:45 AM', duration: '4 min', type: 'task' },
]

const chartData = [
  { day: 'Mon', value: 55 },
  { day: 'Tue', value: 75 },
  { day: 'Wed', value: 48 },
  { day: 'Thu', value: 90 },
  { day: 'Fri', value: 68 },
  { day: 'Sat', value: 40 },
  { day: 'Sun', value: 62 },
]

function App() {
  const [active, setActive] = useState('Overview')

  const menu = [
    {
      section: 'WORKSPACE',
      items: ['Overview', 'Activity', 'Flow Sessions', 'Context Switching'],
    },
    {
      section: 'ANALYTICS',
      items: ['Developer Insights', 'Reports'],
    },
  ]

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-icon">C</div>
          <div>
            <h2>CogniStream</h2>
            <span>DEVELOPER ANALYTICS</span>
          </div>
        </div>

        <div className="workspace-label">WORKSPACE</div>

        <div className="workspace-card">
          <div className="workspace-avatar">D</div>
          <div>
            <strong>Developer Space</strong>
            <small>Personal workspace</small>
          </div>
          <span className="chevron">⌄</span>
        </div>

        {menu.map((group) => (
          <div className="nav-group" key={group.section}>
            <p className="nav-heading">{group.section}</p>

            {group.items.map((item) => {
              const icons = {
                Overview: '◫',
                Activity: '◷',
                'Flow Sessions': '◎',
                'Context Switching': '⇄',
                'Developer Insights': '◈',
                Reports: '▤',
              }

              return (
                <button
                  key={item}
                  className={`nav-item ${active === item ? 'active' : ''}`}
                  onClick={() => setActive(item)}
                >
                  <span className="nav-icon">{icons[item]}</span>
                  {item}
                </button>
              )
            })}
          </div>
        ))}

        <div className="sidebar-bottom">
          <div className="help-card">
            <div className="help-icon">?</div>
            <strong>Need help?</strong>
            <p>Explore the CogniStream workspace.</p>
            <button onClick={() => setActive('Reports')}>
              Explore reports →
            </button>
          </div>

          <div className="profile">
            <div className="profile-avatar">U</div>
            <div>
              <strong>Developer</strong>
              <small>Free workspace</small>
            </div>
            <span>•••</span>
          </div>
        </div>
      </aside>

      <main className="main-content">
        <header className="topbar">
          <div className="breadcrumb">
            Workspace <span>/</span> {active}
          </div>

          <div className="top-actions">
            <span className="demo-label">DEMO DATA</span>
            <button className="icon-button" aria-label="Notifications">
              ♧
            </button>
            <div className="top-avatar">U</div>
          </div>
        </header>

        <div className="dashboard">
          {active === 'Activity' ? (
            <>
              <section className="welcome">
                <div>
                  <p className="eyebrow">DEVELOPER WORKSPACE</p>
                  <h1>Activity Overview</h1>
                  <p className="subtitle">
                    Explore your recorded developer activities and tool usage.
                  </p>
                </div>
              </section>

              <ActivityPage />

              <footer className="footer">
                <span>
                  © 2026 CogniStream. Developer workflow analytics.
                </span>
                <span>Sample dashboard · Not connected to live data</span>
              </footer>
            </>
          ) : (
            <>
              <section className="welcome">
                <div>
                  <p className="eyebrow">MONDAY, DECEMBER 28, 2026</p>
                  <h1>
                    {active === 'Overview'
                      ? 'Your workspace at a glance'
                      : active}
                  </h1>
                  <p className="subtitle">
                    Understand your developer workflow and discover your
                    productivity patterns.
                  </p>
                </div>

                <button className="date-button">
                  ▦ &nbsp; Last 7 days &nbsp;⌄
                </button>
              </section>

              <section className="metrics-grid">
                <Metric
                  title="Focus Score"
                  value="84"
                  unit="/100"
                  change="+8.2%"
                  note="vs. previous period"
                  icon="◎"
                />
                <Metric
                  title="Flow Sessions"
                  value="12"
                  unit=""
                  change="+12.5%"
                  note="vs. previous period"
                  icon="◉"
                />
                <Metric
                  title="Active Time"
                  value="6.4"
                  unit="hrs"
                  change="+5.4%"
                  note="vs. previous period"
                  icon="◷"
                />
                <Metric
                  title="Context Switches"
                  value="28"
                  unit=""
                  change="-10.2%"
                  note="vs. previous period"
                  icon="⇄"
                  negative
                />
              </section>

              <section className="charts-grid">
                <div className="panel activity-panel">
                  <div className="panel-heading">
                    <div>
                      <h3>Focus activity</h3>
                      <p>Your weekly workflow overview</p>
                    </div>
                    <button className="select-button">
                      This week ⌄
                    </button>
                  </div>

                  <div className="chart-legend">
                    <span>
                      <i className="legend-dot purple"></i> Focus time
                    </span>
                    <span>
                      <i className="legend-dot blue"></i> Other activity
                    </span>
                  </div>

                  <div className="bar-chart">
                    {chartData.map((item) => (
                      <div className="bar-column" key={item.day}>
                        <div className="bar-track">
                          <div
                            className="bar-fill"
                            style={{ height: `${item.value}%` }}
                          ></div>
                        </div>
                        <span>{item.day}</span>
                      </div>
                    ))}
                  </div>
                </div>

                <div className="panel score-panel">
                  <div className="panel-heading">
                    <div>
                      <h3>Focus distribution</h3>
                      <p>Estimated workflow patterns</p>
                    </div>
                    <button className="more-button">•••</button>
                  </div>

                  <div className="score-circle">
                    <div>
                      <strong>84%</strong>
                      <span>Focus score</span>
                    </div>
                  </div>

                  <div className="distribution">
                    <div>
                      <i className="legend-dot purple"></i>
                      <span>Focused activity</span>
                      <strong>68%</strong>
                    </div>
                    <div>
                      <i className="legend-dot blue"></i>
                      <span>Other activity</span>
                      <strong>22%</strong>
                    </div>
                    <div>
                      <i className="legend-dot grey"></i>
                      <span>Inactive time</span>
                      <strong>10%</strong>
                    </div>
                  </div>
                </div>
              </section>

              <section className="panel tools-panel">
                <div className="panel-heading">
                  <div>
                    <h3>Developer tool usage</h3>
                    <p>Activity distribution across your tools</p>
                  </div>
                  <button className="more-button">•••</button>
                </div>

                <div className="tool-row">
                  <span>VS Code</span>
                  <div className="tool-track">
                    <div style={{ width: '82%' }}></div>
                  </div>
                  <strong>82%</strong>
                </div>

                <div className="tool-row">
                  <span>GitHub</span>
                  <div className="tool-track blue-track">
                    <div style={{ width: '64%' }}></div>
                  </div>
                  <strong>64%</strong>
                </div>

                <div className="tool-row">
                  <span>Slack</span>
                  <div className="tool-track cyan-track">
                    <div style={{ width: '38%' }}></div>
                  </div>
                  <strong>38%</strong>
                </div>

                <div className="tool-row">
                  <span>Jira</span>
                  <div className="tool-track grey-track">
                    <div style={{ width: '24%' }}></div>
                  </div>
                  <strong>24%</strong>
                </div>
              </section>

              <section className="panel recent-panel">
                <div className="panel-heading">
                  <div>
                    <h3>Recent activity</h3>
                    <p>Your latest developer events</p>
                  </div>

                  <button
                    className="view-button"
                    onClick={() => setActive('Activity')}
                  >
                    View all →
                  </button>
                </div>

                <div className="activity-table">
                  {activities.map((activity, index) => (
                    <div className="activity-row" key={index}>
                      <div className={`tool-avatar ${activity.type}`}>
                        {activity.tool}
                      </div>

                      <div className="activity-name">
                        <strong>{activity.name}</strong>
                        <span>{activity.event}</span>
                      </div>

                      <span className="activity-time">
                        {activity.time}
                      </span>

                      <span className="activity-duration">
                        {activity.duration}
                      </span>
                    </div>
                  ))}
                </div>
              </section>

              <footer className="footer">
                <span>
                  © 2026 CogniStream. Developer workflow analytics.
                </span>
                <span>Sample dashboard · Not connected to live data</span>
              </footer>
            </>
          )}
        </div>
      </main>
    </div>
  )
}

function ActivityPage() {
  const codingSessions = activities.filter(
    (activity) => activity.type === 'coding'
  ).length

  const uniqueTools = new Set(
    activities.map((activity) => activity.name)
  ).size

  return (
    <>
      <section className="metrics-grid">
        <Metric
          title="Total Events"
          value={activities.length}
          unit=""
          change="Recorded"
          note="Sample activity records"
          icon="◷"
        />

        <Metric
          title="Coding Sessions"
          value={codingSessions}
          unit=""
          change="Tracked"
          note="VS Code sessions"
          icon="◎"
        />

        <Metric
          title="Tools Used"
          value={uniqueTools}
          unit=""
          change="Unique tools"
          note="Across recorded events"
          icon="▤"
        />

        <Metric
          title="Total Duration"
          value="89"
          unit="min"
          change="Estimated"
          note="Based on sample records"
          icon="◷"
        />
      </section>

      <section className="panel recent-panel">
        <div className="panel-heading">
          <div>
            <h3>All Developer Activities</h3>
            <p>Recorded events across developer tools</p>
          </div>
          <span className="demo-label">DEMO DATA</span>
        </div>

        <div className="activity-table">
          {activities.map((activity, index) => (
            <div className="activity-row" key={index}>
              <div className={`tool-avatar ${activity.type}`}>
                {activity.tool}
              </div>

              <div className="activity-name">
                <strong>{activity.name}</strong>
                <span>{activity.event}</span>
              </div>

              <span className="activity-time">{activity.time}</span>
              <span className="activity-duration">
                {activity.duration}
              </span>
            </div>
          ))}
        </div>
      </section>
    </>
  )
}

function Metric({ title, value, unit, change, note, icon, negative }) {
  return (
    <div className="metric-card">
      <div className="metric-top">
        <span>{title}</span>
        <div className="metric-icon">{icon}</div>
      </div>

      <div className="metric-value">
        {value}
        <small>{unit}</small>
      </div>

      <div className="metric-bottom">
        <span className={negative ? 'change positive' : 'change'}>
          {change}
        </span>
        <span>{note}</span>
      </div>
    </div>
  )
}

export default App
