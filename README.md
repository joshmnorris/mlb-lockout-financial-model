# MLB Lockout Financial Model

An end-to-end data pipeline, being built in Databricks, that models the financial impact of the MLB lockout that began in December 2026.

## Business problem

The longer the lockout lasts, the more it could cost teams, players and fans, but not at the same pace. This project models how the impact grows as games are lost, and uses past work stoppages to inform the estimates. The central question: who is under more pressure to settle, and how does that change over time?

## Who this is for

- **Team CFO:** estimate revenue at risk under different lockout lengths.
- **Players' union analyst:** compare lost player pay with lost team revenue.
- **Baseball fan:** see what a long lockout could mean for the season and the game's recovery.

## Key questions

1. If the lockout lasts a given number of days, how many games are lost, and what does that cost teams and players?
2. Which side loses a larger share of its income at each stage?
3. How far did attendance fall after past work stoppages, and how many seasons did it take to recover?
4. Which teams would have to add or cut payroll under the owners' proposed 2028 salary cap and floor?

## Out of scope

- Predicting when the lockout will end
- Losses to local businesses around ballparks
- Legal arguments
- Individual player contracts

This list will be revisited as the project progresses.

## How facts and estimates are labeled

Every record carries one of two labels:

- `verified_fact`: published by a named source, with a link
- `modeled_estimate`: calculated by this project, with its assumptions stated