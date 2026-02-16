## Animal Detection and Tracking from Video Feeds

## Prototype Phase Image and Video Preprocessing

## Project Overview

This project represents the prototype stage of the Animal Detection and Tracking system.
At this stage, the focus is only on image and video preprocessing. These steps are essential before moving toward detection and tracking using models like YOLO or DeepSORT in later phases.

The purpose of this prototype is to demonstrate how fundamental computer vision operations behave on both static images and continuous video frames. The implementation is built using OpenCV for processing and a simple Tkinter graphical interface for user interaction.

This phase does not include any detection or tracking logic. It strictly prepares visual data for future intelligent analysis.


## Prototype Scope

The current prototype performs basic preprocessing operations that help standardize and simplify visual data. These operations include resizing inputs to a fixed resolution, converting images to grayscale, reducing noise, and highlighting edges.

These preprocessing steps form the foundation for future detection and tracking modules.


## Part A Image Preprocessing

The image preprocessing module allows the user to select an image from the system and apply several computer vision techniques.

## Processing steps performed

The selected image is resized to 640 by 480 pixels to maintain consistent dimensions.
The resized image is converted to grayscale to simplify the data and focus on structural information.
A Gaussian blur filter is applied to reduce noise and smooth the image.
Edge detection is performed using the Canny algorithm to highlight object boundaries and important structural details.

All stages are displayed to the user, and each processed version is saved to disk.

## Image outputs generated

Resized image
Grayscale image
Blurred image
Edge detected image



## Part B Video Preprocessing

The video preprocessing module processes a selected video frame by frame. This demonstrates how preprocessing differs when handling sequential data instead of a single static image.

## Processing steps performed

The selected video is loaded and read frame by frame.
Each frame is resized to 640 by 480 pixels for consistency.
Frames are converted to grayscale to reduce computational complexity.
A Gaussian blur filter is applied to reduce noise in each frame.
Edge detection is performed on every processed frame to highlight structural elements.

During execution, the original and processed frames are displayed in real time. The processed videos are saved to disk after completion.

## Video outputs generated

Grayscale video
Blurred video
Edge detected video

The resized original stream is displayed only for visualization purposes. Saving the processed versions fulfills the requirements of the prototype phase.

## Purpose of This Phase

This prototype demonstrates how raw visual data can be transformed into a cleaner and more structured format before applying advanced detection and tracking algorithms.

The next phases of the project will integrate object detection and tracking modules built on top of this preprocessing foundation.