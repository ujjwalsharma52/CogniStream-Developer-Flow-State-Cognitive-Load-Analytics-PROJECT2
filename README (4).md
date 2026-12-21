# CogniStream --- Developer Flow-State & Cognitive Load Analytics

> A developer-centric analytics platform designed to understand
> engineering productivity by measuring developer flow state and
> cognitive load---not just lines of code, commits, or tickets closed.

## Overview

Engineering productivity is often measured using activity metrics such
as lines of code written and tickets closed. These metrics can miss an
important part of the development process: how easily developers can
stay focused and do meaningful work.

**CogniStream** aims to bring developer activity signals together and
turn them into useful insights about uninterrupted work, context
switching, and possible workflow friction.

## Problem Statement

Traditional engineering metrics focus mainly on output. They do not
always show how frequently developers are interrupted, how much time is
lost while switching between tasks, or whether developers are getting
enough uninterrupted time to work effectively.

CogniStream is designed to help engineering managers understand these
patterns and make better decisions about team workflows and notification
policies.

## Use Case

An Engineering Manager reviews the CogniStream dashboard. Instead of
seeing only how many commits a team has pushed, the manager can review
context-switching trends and identify possible interruptions in
developers' work.

For example, the platform can help highlight periods of uninterrupted
coding activity and patterns that may indicate frequent context
switching. These insights can support improvements to team practices and
developer focus time.

## Key Modules

### 1. Orchestration --- Apache Airflow

-   Schedule and manage data-ingestion workflows using DAGs.
-   Pull developer activity events from sources such as GitHub, Jira,
    Slack, and VS Code ActivityWatch.
-   Coordinate recurring extraction and processing tasks.

### 2. OLAP Database --- ClickHouse

-   Store large volumes of timestamped developer activity events.
-   Support analytical queries over event data.
-   Provide a foundation for querying flow-state and context-switching
    metrics.

### 3. Data Processing --- Python and Polars

-   Process and transform collected activity data.
-   Identify continuous or uninterrupted work periods (Flow-State
    blocks).
-   Detect possible interruption and context-switching triggers.

### 4. Custom Dashboard --- React and Tremor.js

-   Provide a developer-focused analytics interface.
-   Display metrics such as total commits, hours in IDE sessions, and
    context-switching patterns.
-   Present insights in clear charts and dashboard components.

## Technology Stack

  Layer                    Technologies
  ------------------------ --------------------------------------------
  Workflow orchestration   Apache Airflow
  Data ingestion           Python, source APIs
  Data processing          Python, Polars
  OLAP database            ClickHouse
  Frontend                 React
  Dashboard components     Tremor.js
  Activity sources         GitHub, Jira, Slack, VS Code ActivityWatch

## High-Level Data Flow

``` text
GitHub / Jira / Slack / VS Code ActivityWatch
                    |
                    v
          Python API Extraction
                    |
                    v
          Apache Airflow DAGs
                    |
                    v
        Python + Polars Processing
                    |
                    v
              ClickHouse
                    |
                    v
           React + Tremor.js
                    |
                    v
          CogniStream Dashboard
```

## Week-wise Development Plan

  -----------------------------------------------------------------------
  Phase                   Data Engineering        Frontend
  ----------------------- ----------------------- -----------------------
  Week 1                  Build Python extraction Initialize the React
                          scripts for mock        application. Install
                          GitHub, Slack, and IDE  and configure Tremor.js
                          APIs. Set up Airflow to for dashboard
                          schedule and run the    components.
                          scripts daily.          

  Week 2                  Deploy ClickHouse. Use  Build initial UI cards
                          Polars to clean         displaying raw metrics
                          extracted JSON payloads such as total commits
                          and load them into      and hours in IDE
                          ClickHouse event        sessions.
                          tables.                 

  Mid-Project Review      Demonstrate successful  Validate that Tremor.js
                          Airflow DAG runs. Prove components render
                          the ClickHouse schema   correctly with mock
                          is optimized for        data.
                          time-series querying.   

  Week 3                  Write advanced          Build the
                          SQL/Polars logic to     Context-Switching chart
                          identify uninterrupted  to visualize exactly
                          Flow-State blocks (for  when and why developers
                          example, 90 minutes of  break their flow.
                          coding without a Slack  
                          message).               

  Week 4                  Build a lightweight     Polish the dashboard
                          backend using FastAPI   layout and ensure data
                          to serve aggregated     loads quickly through
                          ClickHouse data         the API layer.
                          securely to the React   
                          frontend.               

  Final Project Review    Deliver an              Deliver a specialized
                          orchestration pipeline  analytics UI measuring
                          that merges diverse     developer friction and
                          developer activity      workflow patterns, not
                          events into a unified   just output.
                          OLAP schema.            
  -----------------------------------------------------------------------

## Expected Outcomes

-   A consolidated view of developer activity events from multiple
    tools.
-   Scheduled and repeatable data-ingestion workflows.
-   Analytical storage for timestamped event data.
-   Identification of uninterrupted work periods and possible context
    switches.
-   A dashboard that helps engineering managers understand workflow
    friction and support developer focus.

## Project Status

This README describes the project scope and the development plan shown
in the project brief. Update this section as implementation progresses,
and document which integrations, metrics, and dashboard features have
been completed and tested.

## Future Enhancements

-   Add more developer-tool integrations.
-   Improve context-switching detection using configurable rules.
-   Add team-level and individual trend comparisons with appropriate
    privacy controls.
-   Introduce configurable reports and notifications.
-   Improve data quality monitoring and dashboard performance.

## Disclaimer

Flow-state and cognitive-load indicators are analytical estimates based
on available activity signals. They should be interpreted as workflow
insights, not as definitive measurements of an individual's attention,
performance, or mental state.
