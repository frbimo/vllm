from openai import OpenAI

client = OpenAI(base_url="http://192.168.8.44:8000/v1", api_key="NOT_NEEDED")
sys_msg = "You translate telecom intents into RDF serialized as JSON-LD that conforms to the TMF Intent Common Model (TIO/ICM)."
user_msg= """Convert the following energy-saving intent into JSON-LD. 
Requirements:
- Emit a single JSON object.
- Include @context with prefixes: icm, ran, t, xsd, intent.
- Coerce these properties to IRIs: icm:target, ran:eligibleCells, ran:excludedSites.
- Use t:Duration for durations (t:numericDuration + t:temporalUnit).
- Do not add commentary.

Input (natural language):
"Put low-traffic cells in sleep mode during 22:00–05:00 UTC; target ClusterNorth01; eligible cells N01-001,N01-007; report every 30 minutes."."}
"""

resp = client.chat.completions.create(
    model="./phi-3-mini-4k-instruct",
    #model="./phi-4-mini-instruct",
    messages=[{"role": "system", "content": sys_msg}, 
     {"role": "user", "content": user_msg},
     ],
    temperature=0.2,
    max_tokens=1024,
)
print(resp.choices[0].message.content)
