# Pong Game 🏓

A Python implementation of the classic Pong game using the `turtle` module. Two players control paddles to bounce the ball back and forth while trying to score points against each other.

## Features

* Two-player local gameplay
* Smooth ball movement with adjustable speed
* Paddle collision detection
* Wall bounce physics
* Live scoreboard tracking points
* Clean object-oriented design

## Controls

**Right Paddle**

* `↑` — move up
* `↓` — move down

**Left Paddle**

* `W` — move up
* `S` — move down

## How It Works

1. The ball moves continuously across the screen.
2. It bounces off the top and bottom walls.
3. Paddle collisions reverse the ball’s horizontal direction.
4. Missing the ball awards a point to the opposing player.
5. The scoreboard updates in real time.

## Project Structure

```
├── main.py
├── paddle.py
├── ball.py
└── scoreboard.py
```

## Requirements

* Python 3.x
* `turtle` module (built-in)
* `time` module (built-in)

## Running the Game

```bash
python main.py
```

## Learning Goals

This project was built to practice:

* Object-oriented programming
* Game loops and real-time updates
* Collision detection
* Event listeners and key bindings
* Modular code design
