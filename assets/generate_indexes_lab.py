from __future__ import annotations

import json
from datetime import datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "practice-data"
TUTORIALS = ROOT / "tutorials"
DATA.mkdir(parents=True, exist_ok=True)
TUTORIALS.mkdir(parents=True, exist_ok=True)


def dump(name: str, docs: list[dict]) -> None:
    (DATA / name).write_text("\n".join(json.dumps(doc, separators=(",", ":")) for doc in docs), encoding="utf-8")


regions = ["APAC", "EMEA", "AMER", "IN"]
statuses = ["NEW", "PAID", "PACKED", "SHIPPED", "DELIVERED", "CANCELLED", "RETURNED"]
categories = ["laptop", "mobile", "tablet", "monitor", "keyboard", "router", "camera", "speaker"]
cities = [
    ("Mumbai", [72.8777, 19.0760]), ("Bengaluru", [77.5946, 12.9716]), ("Hyderabad", [78.4867, 17.3850]),
    ("Delhi", [77.1025, 28.7041]), ("Chennai", [80.2707, 13.0827]), ("Pune", [73.8567, 18.5204]),
    ("Kolkata", [88.3639, 22.5726]), ("Ahmedabad", [72.5714, 23.0225])
]

customers = []
for i in range(1, 501):
    city, coords = cities[i % len(cities)]
    customers.append({
        "_id": i,
        "customerId": f"CUST{i:04d}",
        **({"email": f"user{i:04d}@example.com"} if i % 7 != 0 else {}),
        "phone": f"+91-90000{i:05d}",
        "region": regions[i % len(regions)],
        "city": city,
        "location": {"type": "Point", "coordinates": [coords[0] + (i % 10) * 0.002, coords[1] + (i % 8) * 0.002]},
        "isActive": i % 9 != 0,
        "tier": ["bronze", "silver", "gold", "platinum"][i % 4],
        "lifetimeValue": 1000 + (i * 137) % 90000,
        "createdAt": (datetime(2025, 1, 1) + timedelta(days=i % 420)).isoformat() + "Z",
        "preferences": {
            "newsletter": i % 3 == 0,
            "channels": ["email", "sms"] if i % 5 == 0 else ["email"],
            "brands": [f"brand{i % 12}", f"brand{(i + 3) % 12}"]
        }
    })

orders = []
for i in range(1, 5001):
    customer_id = (i % 500) + 1
    category = categories[i % len(categories)]
    status = statuses[i % len(statuses)]
    amount = 500 + (i * 71) % 120000
    ordered = datetime(2026, 1, 1) + timedelta(minutes=i * 17)
    orders.append({
        "_id": i,
        "orderId": f"ORD{i:06d}",
        "customerId": f"CUST{customer_id:04d}",
        "region": regions[i % len(regions)],
        "status": status,
        "category": category,
        "amount": amount,
        "orderedAt": ordered.isoformat() + "Z",
        "items": [
            {"sku": f"SKU{(i + j) % 1200:05d}", "category": categories[(i + j) % len(categories)], "qty": (j % 3) + 1}
            for j in range(1, (i % 4) + 2)
        ],
        "tags": [category, status.lower(), regions[i % len(regions)].lower()],
        "payment": {"method": ["card", "upi", "wallet", "cod"][i % 4], "riskScore": (i * 13) % 100},
        "notes": f"{category} order for {regions[i % len(regions)]} customer with status {status}"
    })

products = []
for i in range(1, 1001):
    category = categories[i % len(categories)]
    products.append({
        "_id": i,
        "sku": f"SKU{i:05d}",
        "name": f"{category.title()} Model {i}",
        "category": category,
        "brand": f"brand{i % 12}",
        "price": 300 + (i * 97) % 80000,
        "stock": (i * 19) % 500,
        "description": f"High performance {category} for office gaming travel students and business users",
        "attributes": {
            "color": ["black", "white", "silver", "blue"][i % 4],
            "warrantyMonths": [6, 12, 24, 36][i % 4],
            "rating": round(3 + (i % 20) / 10, 1)
        }
    })

sessions = []
now = datetime(2026, 7, 15, 9, 0, 0)
for i in range(1, 801):
    sessions.append({
        "_id": i,
        "sessionId": f"SESS{i:06d}",
        "customerId": f"CUST{(i % 500) + 1:04d}",
        "createdAt": (now - timedelta(minutes=i * 4)).isoformat() + "Z",
        "expiresAt": (now + timedelta(minutes=(i % 240) - 60)).isoformat() + "Z",
        "ipAddress": f"10.10.{i % 255}.{(i * 7) % 255}",
        "device": ["desktop", "mobile", "tablet"][i % 3]
    })

events = []
for i in range(1, 3001):
    events.append({
        "_id": i,
        "eventId": f"EVT{i:07d}",
        "customerId": f"CUST{(i % 500) + 1:04d}",
        "eventType": ["view", "cart", "checkout", "payment", "support"][i % 5],
        "occurredAt": (datetime(2026, 4, 1) + timedelta(seconds=i * 91)).isoformat() + "Z",
        "source": ["web", "app", "store"][i % 3],
        "payload": {
            "campaign": f"campaign-{i % 20}",
            "metadata": {
                "browser": ["Chrome", "Edge", "Firefox", "Safari"][i % 4],
                "path": f"/catalog/{categories[i % len(categories)]}/{i % 100}"
            }
        }
    })

dump("customers.json", customers)
dump("orders.json", orders)
dump("products.json", products)
dump("sessions.json", sessions)
dump("events.json", events)


STYLE = """
<style>
body{margin:0;font-family:Segoe UI,Arial,sans-serif;color:#172033;background:#fff;line-height:1.6}
header{background:#123f67;color:white;padding:30px 42px}header h1{margin:0;font-size:34px}header p{max-width:1050px;color:#e7f2ff}
main{max-width:1150px;margin:0 auto;padding:28px}section{border-bottom:1px solid #d6dee8;padding:22px 0}
h2{color:#123f67;margin:0 0 12px}h3{color:#24533f;margin:18px 0 8px}
code{font-family:Consolas,monospace;background:#eef3f8;padding:2px 5px;border-radius:4px}
pre{background:#0e1726;color:#eef7ff;padding:15px;border-radius:8px;overflow:auto}
pre code{background:transparent;color:inherit;padding:0}
table{width:100%;border-collapse:collapse;margin:14px 0}th,td{border:1px solid #d6dee8;padding:10px;text-align:left;vertical-align:top}th{background:#e9f2fb}
.note{border-left:5px solid #0f7b45;background:#eefbf3;padding:12px 15px;border-radius:0 8px 8px 0}
.warn{border-left:5px solid #b7791f;background:#fff8e8;padding:12px 15px;border-radius:0 8px 8px 0}
a{color:#1d4ed8}.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.card{border:1px solid #d6dee8;border-radius:8px;padding:14px}
@media(max-width:800px){.grid{grid-template-columns:1fr}header{padding:24px}main{padding:20px}}
</style>
"""


IMPORT_BLOCK = """mongosh
use index_lab
db.dropDatabase()

mongoimport --db index_lab --collection customers --file practice-data/customers.json
mongoimport --db index_lab --collection orders --file practice-data/orders.json
mongoimport --db index_lab --collection products --file practice-data/products.json
mongoimport --db index_lab --collection sessions --file practice-data/sessions.json
mongoimport --db index_lab --collection events --file practice-data/events.json"""


def page(slug: str, title: str, body: str) -> None:
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
{STYLE}
</head>
<body>
<header><h1>{title}</h1><p>MongoDB Indexes course lab with restore-ready JSON data and explain-plan based performance comparison.</p></header>
<main>
<p><a href="../index.html">Back to Indexes Home</a></p>
{body}
</main>
</body>
</html>
"""
    (TUTORIALS / f"{slug}.html").write_text(html, encoding="utf-8")


COMMON_SETUP = f"""
<section><h2>Practice Data Restore</h2>
<p>Import the lab data first. Files are JSON Lines format, ready for <code>mongoimport</code>.</p>
<pre><code>{IMPORT_BLOCK}</code></pre>
</section>
<section><h2>How to Compare Performance</h2>
<p>For every index, run the query before creating the index and after creating the index.</p>
<pre><code>db.collection.find(query).explain("executionStats")</code></pre>
<table><tr><th>Field</th><th>Meaning</th></tr>
<tr><td><code>winningPlan.stage</code></td><td>Shows whether MongoDB used <code>COLLSCAN</code>, <code>IXSCAN</code>, <code>TEXT_MATCH</code>, <code>GEO_NEAR</code>, etc.</td></tr>
<tr><td><code>totalDocsExamined</code></td><td>Lower is usually better. A collection scan examines many documents.</td></tr>
<tr><td><code>totalKeysExamined</code></td><td>Shows index entries scanned.</td></tr>
<tr><td><code>executionTimeMillis</code></td><td>Wall-clock query execution time for the explain run.</td></tr></table>
</section>
"""


tutorials = {
    "single-field-index": (
        "Single Field Index",
        "A single field index supports equality, range, and sort operations on one field.",
        "db.orders.createIndex({ status: 1 }, { name: 'idx_status' })",
        "db.orders.find({ status: 'SHIPPED' }).explain('executionStats')",
        "Before the index MongoDB scans the orders collection. After the index the winning plan should use IXSCAN on idx_status."
    ),
    "compound-index": (
        "Compound Index",
        "A compound index stores multiple fields together. Field order matters: equality fields first, then sort/range fields.",
        "db.orders.createIndex({ region: 1, status: 1, orderedAt: -1 }, { name: 'idx_region_status_orderedAt' })",
        "db.orders.find({ region: 'APAC', status: 'SHIPPED' }).sort({ orderedAt: -1 }).explain('executionStats')",
        "The index can filter by region/status and return rows in orderedAt order without a blocking in-memory sort."
    ),
    "multikey-index": (
        "Multikey Index",
        "MongoDB automatically creates a multikey index when the indexed field contains arrays.",
        "db.orders.createIndex({ tags: 1 }, { name: 'idx_tags_multikey' })",
        "db.orders.find({ tags: 'laptop' }).explain('executionStats')",
        "The array values in tags are indexed individually, so matching one tag can use IXSCAN."
    ),
    "unique-index": (
        "Unique Index",
        "A unique index prevents duplicate values and improves lookup performance.",
        "db.customers.createIndex({ customerId: 1 }, { name: 'idx_customerId_unique', unique: true })",
        "db.customers.find({ customerId: 'CUST0100' }).explain('executionStats')",
        "The unique index makes point lookup fast and also enforces one document per customerId."
    ),
    "ttl-index": (
        "TTL Index",
        "A TTL index automatically removes documents after a date/time threshold.",
        "db.sessions.createIndex({ expiresAt: 1 }, { name: 'idx_expiresAt_ttl', expireAfterSeconds: 0 })",
        "db.sessions.find({ expiresAt: { $lte: new Date() } }).explain('executionStats')",
        "The index supports expiry scans. MongoDB's TTL monitor deletes expired documents in the background."
    ),
    "sparse-index": (
        "Sparse Index",
        "A sparse index stores entries only for documents where the indexed field exists. It is useful when many documents omit that field.",
        "db.customers.createIndex({ email: 1 }, { name: 'idx_email_sparse', sparse: true })",
        "db.customers.find({ email: 'user0100@example.com' }).explain('executionStats')",
        "Sparse indexes are useful when many documents omit the field. Be careful: queries looking for missing fields cannot use sparse index safely."
    ),
    "partial-index": (
        "Partial Index",
        "A partial index stores only documents that match a filter expression.",
        "db.customers.createIndex({ tier: 1, lifetimeValue: -1 }, { name: 'idx_active_gold_partial', partialFilterExpression: { isActive: true, tier: 'gold' } })",
        "db.customers.find({ isActive: true, tier: 'gold', lifetimeValue: { $gt: 30000 } }).sort({ lifetimeValue: -1 }).explain('executionStats')",
        "Partial indexes are smaller than full indexes and perform well when every query includes the partial filter condition."
    ),
    "text-index": (
        "Text Index",
        "A text index supports text search over string fields.",
        "db.products.createIndex({ name: 'text', description: 'text' }, { name: 'idx_product_text' })",
        "db.products.find({ $text: { $search: 'gaming laptop' } }, { score: { $meta: 'textScore' }, name: 1 }).sort({ score: { $meta: 'textScore' } }).explain('executionStats')",
        "The winning plan should include text search stages instead of scanning all product descriptions."
    ),
    "geospatial-index": (
        "2dsphere Geospatial Index",
        "A 2dsphere index supports location queries on GeoJSON data.",
        "db.customers.createIndex({ location: '2dsphere' }, { name: 'idx_location_2dsphere' })",
        "db.customers.find({ location: { $near: { $geometry: { type: 'Point', coordinates: [72.8777, 19.0760] }, $maxDistance: 50000 } } }).explain('executionStats')",
        "The query uses the geospatial index to search nearby customers instead of checking every coordinate manually."
    ),
    "hashed-index": (
        "Hashed Index",
        "A hashed index stores hashes of field values. It is useful for equality lookups and hashed shard keys, not range queries.",
        "db.events.createIndex({ customerId: 'hashed' }, { name: 'idx_customerId_hashed' })",
        "db.events.find({ customerId: 'CUST0100' }).explain('executionStats')",
        "Equality queries can use the hashed index. Range queries on customerId cannot use it as an ordered range index."
    ),
    "wildcard-index": (
        "Wildcard Index",
        "A wildcard index can index dynamic or unknown fields, commonly inside flexible metadata documents.",
        "db.events.createIndex({ 'payload.$**': 1 }, { name: 'idx_payload_wildcard' })",
        "db.events.find({ 'payload.metadata.browser': 'Chrome' }).explain('executionStats')",
        "The wildcard index helps when the application queries many unpredictable fields under payload."
    ),
    "hidden-index": (
        "Hidden Index",
        "A hidden index is maintained but ignored by the query planner. It is useful for testing whether an index can be removed.",
        "db.orders.createIndex({ 'payment.method': 1, status: 1 }, { name: 'idx_payment_status_hidden', hidden: true })",
        "db.orders.find({ 'payment.method': 'upi', status: 'PAID' }).explain('executionStats')",
        "While hidden, the planner does not use it. Unhide it with collMod and compare explain output."
    ),
    "covered-query": (
        "Covered Query",
        "A covered query is not an index type. It is a performance pattern where the index contains every field needed by filter, sort, and projection.",
        "db.orders.createIndex({ status: 1, orderedAt: -1, orderId: 1, amount: 1 }, { name: 'idx_covered_status_order' })",
        "db.orders.find({ status: 'SHIPPED' }, { _id: 0, orderId: 1, amount: 1, orderedAt: 1 }).sort({ orderedAt: -1 }).explain('executionStats')",
        "A good covered query has totalDocsExamined equal to 0 because MongoDB answers from the index keys."
    ),
}

for slug, (title, concept, create_index, query, comparison) in tutorials.items():
    extra = ""
    if slug == "hidden-index":
        extra = """<h3>Unhide and Compare</h3><pre><code>db.runCommand({
  collMod: "orders",
  index: { name: "idx_payment_status_hidden", hidden: false }
})

db.orders.find({ "payment.method": "upi", status: "PAID" }).explain("executionStats")</code></pre>"""
    body = f"""{COMMON_SETUP}
<section><h2>Concept</h2><p>{concept}</p></section>
<section><h2>Create Index</h2><pre><code>{create_index}</code></pre></section>
<section><h2>Hands-on Query</h2><pre><code>{query}</code></pre></section>
<section><h2>Performance Comparison</h2><table><tr><th>Before Index</th><th>After Index</th></tr>
<tr><td>Usually <code>COLLSCAN</code>, high <code>totalDocsExamined</code>, and slower execution.</td><td>{comparison}</td></tr></table>{extra}</section>
<section><h2>Cleanup</h2><pre><code>db.orders.dropIndexes()
db.customers.dropIndexes()
db.products.dropIndexes()
db.sessions.dropIndexes()
db.events.dropIndexes()</code></pre><p>Run cleanup only when you want to reset the lab.</p></section>"""
    page(slug, title, body)


home_links = "\n".join(f'<li><a href="tutorials/{slug}.html">{title}</a></li>' for slug, (title, *_rest) in tutorials.items())
home = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>MongoDB Indexes Tutorial Lab</title>{STYLE}</head>
<body><header><h1>MongoDB Indexes Tutorial Lab</h1><p>Separate tutorial and hands-on pages for every major MongoDB index type, with restore-ready JSON data and clear explain-plan performance comparison.</p></header>
<main>
<section><h2>Practice Data Files</h2><p>All files are JSON Lines format and ready for <code>mongoimport</code>.</p>
<table><tr><th>File</th><th>Collection</th><th>Records</th><th>Used For</th></tr>
<tr><td><code>practice-data/customers.json</code></td><td>customers</td><td>500</td><td>unique, sparse, partial, geospatial</td></tr>
<tr><td><code>practice-data/orders.json</code></td><td>orders</td><td>5000</td><td>single field, compound, multikey, covered query</td></tr>
<tr><td><code>practice-data/products.json</code></td><td>products</td><td>1000</td><td>text index</td></tr>
<tr><td><code>practice-data/sessions.json</code></td><td>sessions</td><td>800</td><td>TTL index</td></tr>
<tr><td><code>practice-data/events.json</code></td><td>events</td><td>3000</td><td>hashed and wildcard indexes</td></tr></table></section>
<section><h2>Restore / Import Commands</h2><pre><code>{IMPORT_BLOCK}</code></pre></section>
<section><h2>Tutorial Pages</h2><ul>{home_links}</ul></section>
<section><h2>Performance Comparison Method</h2><p>Each lab compares <code>explain("executionStats")</code> before and after index creation. Focus on <code>winningPlan</code>, <code>totalDocsExamined</code>, <code>totalKeysExamined</code>, and <code>executionTimeMillis</code>.</p></section>
</main></body></html>"""
(ROOT / "index.html").write_text(home, encoding="utf-8")

print(f"Generated {len(tutorials)} tutorials and 5 practice data files in {ROOT}")

