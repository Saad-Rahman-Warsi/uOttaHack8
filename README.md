# uOttaHack8

A hackathon project built for **uOttaHack 8** that connects a **physical LED + switch setup** with a **microservice backend**.

The goal of the project was to create a simple IoT workflow where toggling a physical switch changes the LED state and also sends an **HTTP request** to a backend service, which records when the LED was toggled.

---

## Overview

This project combines **hardware interaction** with a **microservice-based backend**.

### Core idea

* A **physical switch** is used to control an **LED**
* When the switch is toggled:

  * the LED state changes
  * an **HTTP request** is sent to a backend microservice
* The backend service records the toggle event, such as when the LED was turned on or off

This allows the system to connect a real-world hardware action to a software backend that can monitor and store device activity.

---

## Features

* **Physical switch controls LED state**
* **HTTP request sent on toggle**
* **Backend microservice records toggle events**
* **Microservice-based project structure**
* **Kubernetes deployment files included**
* **Hackathon prototype integrating embedded / IoT logic with backend services**

---

## How It Works

### 1. Switch input

A hardware switch is connected to the LED control logic.

### 2. LED toggle

When the switch changes state:

* the LED is turned **on** or **off**

### 3. HTTP request to backend

At the same time, the device/application sends an **HTTP request** to a backend microservice.

### 4. Event recording

The backend receives the request and records that the LED was toggled.

This can be used for:

* event logging
* monitoring device usage
* tracking LED state changes over time
* connecting embedded systems to a cloud/backend service

---

# Project Purpose

This project was created as a hackathon prototype to demonstrate how a **hardware event** can trigger both:

1. a **local physical action** (toggling an LED), and
2. a **remote backend action** (logging the toggle through an HTTP microservice).

It showcases a simple end-to-end IoT workflow:
**switch → LED change → HTTP request → backend record**

---

# Repository Structure

A simplified view of the repository is:

```text
uOttaHack8/
├── kubernetes-configration/          # Kubernetes/OpenShift deployment files
├── messagesecurity-microservice/     # Backend / microservice code
├── qnx_code/                         # Hardware / device-side code or experiments
└── README.md
```

> **Note:** Some of the microservice folder names are **not fully representative of their final purpose** because the project was built under hackathon time constraints.

---

# Notes About Naming

This repository was developed quickly during a hackathon, so some folder names and microservice names may not perfectly reflect the final project behavior.

For example:

* a service name may sound unrelated to LED logging
* a folder may contain code that was repurposed during the event
* deployment/service names may be generic or left over from earlier experiments

The important project behavior is:

> **Toggling the physical switch changes the LED state and sends an HTTP request to a microservice that records the toggle event.**

---

# Architecture

## High-level flow

```text
Physical Switch
      ↓
Toggle detected
      ↓
LED state changes
      ↓
HTTP request sent to backend microservice
      ↓
Microservice records the toggle event
```

---

# Components

## 1. Hardware / Device Side

Responsible for:

* reading the switch state
* toggling the LED
* sending the HTTP request when a toggle occurs

This logic may be located in the embedded/device-side code portion of the repository.

---

## 2. Backend Microservice

Responsible for:

* receiving HTTP requests from the device/application
* recording or logging when the LED was toggled
* potentially storing state changes or timestamps

---

## 3. Deployment Configuration

The repository includes deployment configuration for services, likely intended for a Kubernetes/OpenShift environment.

This makes it possible to deploy the backend services in a containerized environment.

---

# Technologies Used

Based on the repository contents, this project includes a mix of:

* **Java** — backend / microservice logic
* **Python** — device-side scripts or supporting logic
* **Docker** — containerization support
* **Kubernetes YAML** — service deployment and configuration
* **HTTP communication** — used to send LED toggle events to the backend

---

# Example Workflow

A typical workflow for the system is:

1. User toggles the physical switch
2. LED changes state
3. Device-side code sends an HTTP request such as:

   * `POST /toggle`
   * or another backend endpoint used in the project
4. Backend service receives the request
5. Backend logs the toggle event

Example recorded information could include:

* LED turned **ON**
* LED turned **OFF**
* timestamp of toggle
* device identifier (if implemented)

---

# Running the Project

## Prerequisites

Depending on which part of the system you want to run, you may need:

* **Python 3.x**
* **Java JDK**
* **Docker**
* **Kubernetes / OpenShift CLI**
* access to the hardware/device environment if testing the LED + switch flow

---

# Clone the Repository

```bash
git clone https://github.com/Saad-Rahman-Warsi/uOttaHack8.git
cd uOttaHack8
```

---

# Running the Backend

If the microservice is a Java service, run it using the appropriate build tool from the service directory.

## Example with Maven

```bash
mvn spring-boot:run
```

## Example with Gradle

```bash
./gradlew bootRun
```

> Replace the above with the exact command used by the service in your repo.

---

# Running the Device / Hardware Side

The device-side code should:

1. detect the switch input
2. toggle the LED
3. send an HTTP request to the backend service

If the device-side implementation is in Python, it may be run with:

```bash
python your_script.py
```

Replace `your_script.py` with the actual script or program used for the hardware logic.

---

# Kubernetes Deployment

The repository includes Kubernetes deployment files under:

```text
kubernetes-configration/
```

If you want to deploy the backend services using Kubernetes, you can apply the manifests with:

```bash
kubectl apply -f kubernetes-configration/
```

Or if using OpenShift:

```bash
oc apply -f kubernetes-configration/
```

---

# What to Update in This README

To make this README fully accurate to your project, you can later update:

## 1. Actual microservice name

Replace generic references like “backend microservice” with the real service that records toggle events.

## 2. Actual endpoint

Document the real endpoint used by the device, for example:

* `POST /led/toggle`
* `POST /record-toggle`
* `GET /toggle-event`

## 3. Event storage behavior

Clarify what “record” means in your project:

* in-memory logging
* console output
* database storage
* file-based logs

## 4. Hardware details

Add:

* what board/device you used
* how the switch and LED were wired
* whether QNX, Raspberry Pi, Arduino, or another platform was used

---

# Possible Improvements

* Add a proper hardware wiring diagram
* Add screenshots or photos of the physical setup
* Document the HTTP endpoint used for toggle recording
* Add example request/response payloads
* Rename services to better match their purpose
* Add a sequence diagram for the LED → HTTP → backend flow
* Add persistent storage for toggle history
* Add a dashboard to visualize LED toggle events

---

# Demo Flow Summary

In one sentence:

> **This project lets a physical switch toggle an LED and simultaneously notify a backend microservice over HTTP so the toggle event can be recorded.**

---

# Author

**Saad Rahman Warsi**

GitHub: [Saad-Rahman-Warsi](https://github.com/Saad-Rahman-Warsi)

---

# Hackathon

Built for **uOttaHack 8** as a fast prototype combining embedded hardware interaction with a microservice backend.

---

# License

Add a license if you want the repository to be reusable by others, such as:

* MIT License
* Apache 2.0

If not needed, you can remove this section.
