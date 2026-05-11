from flask import Blueprint, jsonify


docs_bp = Blueprint("docs", __name__)


@docs_bp.get("/")
def dashboard():
    return (
        """
        <!doctype html>
        <html lang="en">
          <head>
            <meta charset="utf-8">
            <meta name="viewport" content="width=device-width, initial-scale=1">
            <title>Data Analytics Platform</title>
            <style>
              :root {
                color-scheme: light;
                --bg: #f4f7fb;
                --panel: #ffffff;
                --ink: #172033;
                --muted: #637083;
                --line: #d9e1ec;
                --blue: #2563eb;
                --green: #0f9f6e;
                --amber: #b7791f;
                --red: #c2410c;
              }
              * { box-sizing: border-box; }
              body {
                margin: 0;
                background: var(--bg);
                color: var(--ink);
                font-family: Inter, Segoe UI, Arial, sans-serif;
              }
              header {
                background: #10213f;
                color: #fff;
                padding: 22px 28px;
              }
              header h1 {
                margin: 0 0 6px;
                font-size: 26px;
                letter-spacing: 0;
              }
              header p {
                margin: 0;
                color: #c8d4e8;
                font-size: 14px;
              }
              nav {
                display: flex;
                gap: 10px;
                flex-wrap: wrap;
                margin-top: 16px;
              }
              nav a, button {
                border: 1px solid var(--line);
                border-radius: 6px;
                background: #fff;
                color: var(--ink);
                cursor: pointer;
                font: inherit;
                padding: 9px 12px;
                text-decoration: none;
              }
              nav a {
                background: rgba(255, 255, 255, 0.1);
                border-color: rgba(255, 255, 255, 0.25);
                color: #fff;
              }
              main {
                max-width: 1180px;
                margin: 0 auto;
                padding: 24px;
              }
              .grid {
                display: grid;
                gap: 16px;
              }
              .metrics {
                grid-template-columns: repeat(4, minmax(0, 1fr));
              }
              .two {
                grid-template-columns: 1.1fr 0.9fr;
                margin-top: 16px;
              }
              .card {
                background: var(--panel);
                border: 1px solid var(--line);
                border-radius: 8px;
                padding: 16px;
                box-shadow: 0 1px 2px rgba(16, 33, 63, 0.05);
              }
              .metric span {
                color: var(--muted);
                display: block;
                font-size: 13px;
                margin-bottom: 8px;
              }
              .metric strong {
                display: block;
                font-size: 30px;
                line-height: 1;
              }
              h2 {
                font-size: 18px;
                margin: 0 0 14px;
              }
              label {
                color: var(--muted);
                display: block;
                font-size: 13px;
                margin: 0 0 6px;
              }
              input {
                border: 1px solid var(--line);
                border-radius: 6px;
                font: inherit;
                margin-bottom: 12px;
                padding: 9px 10px;
                width: 100%;
              }
              button.primary {
                background: var(--blue);
                border-color: var(--blue);
                color: #fff;
              }
              table {
                border-collapse: collapse;
                width: 100%;
              }
              th, td {
                border-bottom: 1px solid var(--line);
                font-size: 14px;
                padding: 10px 8px;
                text-align: left;
                vertical-align: top;
              }
              th {
                color: var(--muted);
                font-size: 12px;
                text-transform: uppercase;
              }
              .status {
                border-radius: 999px;
                display: inline-block;
                font-size: 12px;
                padding: 4px 8px;
              }
              .processed { background: #e8f7f1; color: var(--green); }
              .pending { background: #fff7e8; color: var(--amber); }
              .failed { background: #fff0e8; color: var(--red); }
              .message {
                color: var(--muted);
                font-size: 14px;
                min-height: 20px;
              }
              .hierarchy-item {
                border-left: 3px solid var(--blue);
                margin-bottom: 10px;
                padding-left: 12px;
              }
              .hierarchy-item strong { display: block; }
              .hierarchy-item span { color: var(--muted); font-size: 14px; }
              @media (max-width: 860px) {
                main { padding: 16px; }
                .metrics, .two { grid-template-columns: 1fr; }
              }
            </style>
          </head>
          <body>
            <header>
              <h1>Data Analytics Platform</h1>
              <p>Upload business data, process it with Python, and expose dashboard-ready analytics APIs.</p>
              <nav>
                <a href="/docs">API Docs</a>
                <a href="/openapi.json">OpenAPI JSON</a>
                <a href="/health">Health</a>
              </nav>
            </header>
            <main>
              <section class="grid metrics">
                <div class="card metric"><span>Datasets</span><strong id="datasets">0</strong></div>
                <div class="card metric"><span>Rows Processed</span><strong id="rows">0</strong></div>
                <div class="card metric"><span>Columns Processed</span><strong id="columns">0</strong></div>
                <div class="card metric"><span>Revenue</span><strong id="revenue">$0</strong></div>
              </section>

              <section class="grid two">
                <div class="card">
                  <h2>Upload Dataset</h2>
                  <form id="upload-form">
                    <label for="dataset-name">Dataset name</label>
                    <input id="dataset-name" name="name" value="Video Metrics">
                    <label for="dataset-file">CSV or Excel file</label>
                    <input id="dataset-file" name="file" type="file" accept=".csv,.xlsx,.xls" required>
                    <button class="primary" type="submit">Upload and Process</button>
                  </form>
                  <p class="message" id="upload-message"></p>
                </div>

                <div class="card">
                  <h2>Create Task Hierarchy</h2>
                  <form id="task-form">
                    <label for="duty">Duty</label>
                    <input id="duty" value="Reporting">
                    <label for="task">Task</label>
                    <input id="task" value="Publish">
                    <label for="subtask">Subtask</label>
                    <input id="subtask" value="Power BI refresh">
                    <label for="owner">Owner</label>
                    <input id="owner" value="Rahul">
                    <button class="primary" type="submit">Save Hierarchy</button>
                  </form>
                  <p class="message" id="task-message"></p>
                </div>
              </section>

              <section class="grid two">
                <div class="card">
                  <h2>Datasets</h2>
                  <table>
                    <thead><tr><th>Name</th><th>Rows</th><th>Columns</th><th>Status</th></tr></thead>
                    <tbody id="dataset-table"></tbody>
                  </table>
                </div>
                <div class="card">
                  <h2>Hierarchy</h2>
                  <div id="hierarchy"></div>
                </div>
              </section>
            </main>

            <script>
              const fmt = new Intl.NumberFormat();

              async function getJson(url, options) {
                const response = await fetch(url, options);
                const data = await response.json();
                if (!response.ok) throw new Error(data.error || "Request failed");
                return data;
              }

              async function refreshDashboard() {
                const [metrics, datasets, hierarchy, revenue] = await Promise.all([
                  getJson("/api/analytics/dashboard"),
                  getJson("/api/data/datasets"),
                  getJson("/api/analytics/hierarchy"),
                  getJson("/api/analytics/revenue")
                ]);

                document.querySelector("#datasets").textContent = fmt.format(metrics.datasets || 0);
                document.querySelector("#rows").textContent = fmt.format(metrics.rows_processed || 0);
                document.querySelector("#columns").textContent = fmt.format(metrics.columns_processed || 0);
                document.querySelector("#revenue").textContent = `$${fmt.format((revenue.revenue || {}).total || 0)}`;

                document.querySelector("#dataset-table").innerHTML = datasets.datasets.map((item) => `
                  <tr>
                    <td>${item.name}</td>
                    <td>${fmt.format(item.rows_count)}</td>
                    <td>${fmt.format(item.columns_count)}</td>
                    <td><span class="status ${item.status}">${item.status}</span></td>
                  </tr>
                `).join("") || `<tr><td colspan="4">No datasets uploaded yet.</td></tr>`;

                const hierarchyHtml = Object.entries(hierarchy.hierarchy || {}).flatMap(([duty, tasks]) =>
                  Object.entries(tasks).map(([task, subtasks]) => `
                    <div class="hierarchy-item">
                      <strong>${duty}</strong>
                      <span>${task} -> ${subtasks.join(", ")}</span>
                    </div>
                  `)
                ).join("");
                document.querySelector("#hierarchy").innerHTML = hierarchyHtml || "No hierarchy records yet.";
              }

              document.querySelector("#upload-form").addEventListener("submit", async (event) => {
                event.preventDefault();
                const message = document.querySelector("#upload-message");
                message.textContent = "Uploading...";
                try {
                  const formData = new FormData(event.target);
                  const result = await getJson("/api/data/upload", { method: "POST", body: formData });
                  message.textContent = `Uploaded ${result.dataset.name}: ${result.dataset.rows_count} rows processed.`;
                  event.target.reset();
                  document.querySelector("#dataset-name").value = "Video Metrics";
                  await refreshDashboard();
                } catch (error) {
                  message.textContent = error.message;
                }
              });

              document.querySelector("#task-form").addEventListener("submit", async (event) => {
                event.preventDefault();
                const message = document.querySelector("#task-message");
                message.textContent = "Saving...";
                try {
                  const payload = {
                    duty: document.querySelector("#duty").value,
                    task: document.querySelector("#task").value,
                    subtask: document.querySelector("#subtask").value,
                    owner: document.querySelector("#owner").value
                  };
                  await getJson("/api/tasks", {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify(payload)
                  });
                  message.textContent = "Hierarchy saved.";
                  await refreshDashboard();
                } catch (error) {
                  message.textContent = error.message;
                }
              });

              refreshDashboard().catch((error) => {
                document.querySelector("#dataset-table").innerHTML = `<tr><td colspan="4">${error.message}</td></tr>`;
              });
            </script>
          </body>
        </html>
        """,
        200,
        {"Content-Type": "text/html"},
    )


@docs_bp.get("/docs")
def index():
    return (
        """
        <!doctype html>
        <html>
          <head>
            <title>Data Analytics Platform API</title>
            <link rel="stylesheet" href="https://unpkg.com/swagger-ui-dist/swagger-ui.css">
          </head>
          <body>
            <div id="swagger-ui"></div>
            <script src="https://unpkg.com/swagger-ui-dist/swagger-ui-bundle.js"></script>
            <script>
              SwaggerUIBundle({ url: "/openapi.json", dom_id: "#swagger-ui" });
            </script>
          </body>
        </html>
        """,
        200,
        {"Content-Type": "text/html"},
    )


@docs_bp.get("/openapi.json")
def openapi_spec():
    return jsonify(
        {
            "openapi": "3.0.3",
            "info": {
                "title": "Data Analytics Platform API",
                "version": "0.1.0",
                "description": "Flask API for dataset ingestion, analytics, Azure Blob Storage, and task hierarchy management.",
            },
            "paths": {
                "/health": {"get": {"summary": "Service health check"}},
                "/version": {"get": {"summary": "Service version metadata"}},
                "/api/data/upload": {
                    "post": {"summary": "Upload and profile a CSV or Excel dataset"}
                },
                "/api/data/datasets": {"get": {"summary": "List uploaded datasets"}},
                "/api/data/datasets/{dataset_id}": {
                    "get": {"summary": "Get dataset metadata"}
                },
                "/api/data/datasets/{dataset_id}/query": {
                    "get": {"summary": "Query dataset rows with optional column filter"}
                },
                "/api/analytics/dashboard": {
                    "get": {"summary": "Dataset processing dashboard metrics"}
                },
                "/api/analytics/hierarchy": {
                    "get": {"summary": "Duty to task to subtask hierarchy metrics"}
                },
                "/api/analytics/revenue": {
                    "get": {"summary": "Revenue analytics from uploaded datasets"}
                },
                "/api/analytics/performance": {
                    "get": {"summary": "Video processing performance analytics"}
                },
                "/api/analytics/patients": {
                    "get": {"summary": "Patient analytics from uploaded datasets"}
                },
                "/api/azure/blobs": {
                    "get": {"summary": "List Azure Blob Storage objects"}
                },
                "/api/azure/stats": {
                    "get": {"summary": "Summarize Azure Blob Storage usage"}
                },
                "/api/azure/process/{blob_name}": {
                    "post": {"summary": "Download an Azure blob and process it as a dataset"}
                },
                "/api/powerbi/status": {
                    "get": {"summary": "Power BI integration configuration status"}
                },
                "/api/powerbi/refresh": {
                    "post": {"summary": "Trigger a Power BI dataset refresh"}
                },
                "/api/tasks": {
                    "get": {"summary": "List hierarchy tasks"},
                    "post": {"summary": "Create a duty/task/subtask entry"},
                },
                "/api/tasks/validate": {
                    "get": {"summary": "Validate hierarchy data quality"}
                },
            },
        }
    )
