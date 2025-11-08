# 🧮 3D Model Rendering and Polygon Visualization

---

## 🎯 Overview
This project focuses on implementing a **simple 3D model viewer and renderer** from scratch, without using external 3D engines.  
It includes loading a model from a file, projecting it onto a 2D plane, drawing lines and polygons, and adding shading, lighting, and visibility algorithms.

---

## ⚙️ Description

### 1️⃣ Model Class
Class `Model` that contains:

- **Field:** an array of 3D coordinates (points).  
  Each coordinate is a vector `(X, Y, Z)`.  
- **Methods:**  
  - initialize the array of 3D coordinates;  
  - get a 3D coordinate by its index.

---

### 2️⃣ Loading Vertices
Read lines from a file containing vertex data in the format:
v X1 Y1 Z1
v X2 Y2 Z2
...

Load this data into the `Model` class instance.

---

### 3️⃣ Drawing Vertices
Using **PIL (Python Imaging Library)**, draw all vertices on a 2D image (ignoring the Z coordinate).  
Image size: **1000 × 1000 px**

Try several coordinate transformations for scaling and translation:
[50 * X + 500, 50 * Y + 500]
[100 * X + 500, 100 * Y + 500]
[500 * X + 500, 500 * Y + 500]
[4000 * X + 500, 4000 * Y + 500]



---

### 4️⃣ Line Drawing Algorithms
Implement line drawing algorithms, **including Bresenham’s algorithm**.  

For each:
- create an image of **200 × 200 px**;
- draw a “star” — multiple lines radiating from one point to others;
- display or save each result separately.

---

### 5️⃣ Loading Polygons
Read polygon data from a file in OBJ-like format:
f v1/vt1/vn1 v2/vt2/vn2 v3/vt3/vn3
Load only vertex index triples `(v1, v2, v3)` corresponding to previously loaded vertices.  
Note: vertex numbering starts from **1**.

---

### 6️⃣ Drawing Polygons
Draw all polygon edges using the vertex indices.  
To speed up drawing, precompute “screen” coordinates as:
[4000 * X + 500, 4000 * Y + 500]

---

### 7️⃣ Filled Triangle Rendering
Implement a **filled triangle** drawing algorithm using **barycentric coordinates**.

---

### 8️⃣ Model Visualization
Render the full model by drawing all polygons.  
- Each polygon should be filled with a **random color** for clarity.

---

### 9️⃣ Normal Calculation and Back-Face Culling
For every polygon:
- compute the **normal vector**;
- normalize it;
- perform **back-face culling** — skip polygons with **normal.z > 0**.

---

### 🔟 Simple Lighting
Implement a basic lighting model:
- the brightness of each polygon color is proportional to **−normal.z**.  
- darker faces correspond to surfaces turned away from the viewer.

---

### 1️⃣1️⃣ Z-Buffer (Depth Buffer)
Add **hidden surface removal** using a **Z-buffer**:
- store depth values for each pixel;
- update pixel color only if the new polygon is closer.

---

## 🧩 Summary 

1. Create and populate the `Model` class.  
2. Load vertex (`v`) and polygon (`f`) data.  
3. Implement and test line drawing algorithms.  
4. Draw polygon outlines.  
5. Implement barycentric triangle filling.  
6. Render random-colored faces.  
7. Compute normals and perform back-face culling.  
8. Add lighting and Z-buffer rendering.

---

## 📊 Results
- Images of line drawing algorithms (comparison of methods).  
- 2D projection of a loaded 3D model.  
- Rendered polygonal model with:
  - color filling,  
  - back-face culling,  
  - simple lighting,  
  - Z-buffer hidden surface removal.
