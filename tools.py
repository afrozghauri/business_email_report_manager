import json
import math
from datetime import datetime
from ddgs import DDGS

def calculate(expression):
    """Calculate financial values accurately."""
    try:
        allowed_names = {"sqrt": math.sqrt, "abs": abs, "round": round}
        result = eval(expression, {"__builtins__": {}}, allowed_names)
        return json.dumps({"result": result})
    except Exception as e:
        return json.dumps({"error": str(e)})
    
def web_search(query):
    """Search the web for real business information using ddgs."""
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=2))

        if not results:
            return json.dumps({
                "results": "No results found for this query.",
                "query": query
            })

        formatted = []
        for r in results:
            formatted.append({
                "title": r["title"],
                "summary": r["body"],
                "url": r["href"]
            })

        return json.dumps({
            "results": formatted,
            "query": query
        })

    except Exception as e:
        return json.dumps({
            "error": str(e),
            "query": query
        })
    

def analyze_data(data_string, operation):
    """Analyze business data and return calculated metrics."""
    try:
        data = json.loads(data_string)

        if isinstance(data, list):
            values = [float(x) for x in data]
        elif isinstance(data, dict):
            values = [float(v) for v in data.values()]
        else:
            return json.dumps({"error": "Data must be a list or dictionary"})

        if len(values) == 0:
            return json.dumps({"error": "No data provided"})

        results = {
            "count": len(values),
            "sum": sum(values),
            "average": sum(values) / len(values),
            "max": max(values),
            "min": min(values),
            "growth_rate": round(((values[-1] - values[0]) / values[0]) * 100, 2)
        }

        if operation in results:
            return json.dumps({"result": results[operation], "all_metrics": results})
        
        return json.dumps({"all_metrics": results})

    except Exception as e:
        return json.dumps({"error": str(e)})
    
def format_report(report_type, data, period):
    """Format business data into a professional report structure."""
    try:
        templates = {
            "sales": {
                "header": f"{period} Sales Performance Report",
                "sections": ["Executive Summary", "Key Metrics", "Analysis", "Recommendations"]
            },
            "revenue": {
                "header": f"{period} Revenue Report",
                "sections": ["Executive Summary", "Revenue Breakdown", "Growth Analysis", "Forecast"]
            },
            "performance": {
                "header": f"{period} Performance Report",
                "sections": ["Overview", "KPI Summary", "Team Performance", "Improvement Areas"]
            },
            "quarterly": {
                "header": f"{period} Quarterly Business Report",
                "sections": ["Overview", "Financial Highlights", "Operational Updates", "Next Steps"]
            }
        }

        template = templates.get(report_type.lower(), templates["quarterly"])

        return json.dumps({
            "header": template["header"],
            "sections": template["sections"],
            "report_type": report_type,
            "period": period,
            "generated_on": datetime.now().strftime("%B %d, %Y"),
            "data_received": data
        })

    except Exception as e:
        return json.dumps({"error": str(e)})
    
calculator_tool = {
    "type": "function",
    "function": {
        "name": "calculate",
        "description": "Calculate financial values, percentages, and growth rates accurately.",
        "parameters": {
            "type": "object",
            "properties": {
                "expression": {
                    "type": "string",
                    "description": "Math expression like '50000 * 0.15' or '(75000 - 50000) / 50000 * 100' or 'sqrt(144)'"
                }
            },
            "required": ["expression"]
        }
    }
}

web_search_tool = {
    "type": "function",
    "function": {
        "name": "web_search",
        "description": "Search the web for real business information, market trends, industry news, and competitor data.",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Search query like 'latest market trends in tech 2026' or 'B2B email best practices'"
                }
            },
            "required": ["query"]
        }
    }
}

data_analyzer_tool = {
    "type": "function",
    "function": {
        "name": "analyze_data",
        "description": "Analyze business data including sales figures, revenue numbers, and performance metrics. Calculates sum, average, max, min, and growth rate.",
        "parameters": {
            "type": "object",
            "properties": {
                "data_string": {
                    "type": "string",
                    "description": "JSON string of data. Either a list like '[50000, 60000, 70000]' or a dictionary like '{\"Jan\": 50000, \"Feb\": 60000}'"
                },
                "operation": {
                    "type": "string",
                    "description": "Operation to perform: 'sum', 'average', 'max', 'min', 'growth_rate', or 'all'",
                    "enum": ["sum", "average", "max", "min", "growth_rate", "all"]
                }
            },
            "required": ["data_string", "operation"]
        }
    }
}

report_formatter_tool = {
    "type": "function",
    "function": {
        "name": "format_report",
        "description": "Generate a professional report structure with proper sections, headers, and formatting for business reports.",
        "parameters": {
            "type": "object",
            "properties": {
                "report_type": {
                    "type": "string",
                    "description": "Type of report to generate",
                    "enum": ["sales", "revenue", "performance", "quarterly"]
                },
                "data": {
                    "type": "string",
                    "description": "The business data to include in the report as a JSON string"
                },
                "period": {
                    "type": "string",
                    "description": "Time period the report covers, like 'Q1 2026' or 'January 2026'"
                }
            },
            "required": ["report_type", "data", "period"]
        }
    }
}

all_tools = [calculator_tool, web_search_tool, data_analyzer_tool, report_formatter_tool]