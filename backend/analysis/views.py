import pandas as pd
import re
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
import json
from pathlib import Path

# Load sample data
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / 'sample_data.xlsx'

def load_data():
    """Load real estate data from Excel file"""
    try:
        return pd.read_excel(DATA_FILE)
    except FileNotFoundError:
        return pd.DataFrame()

def parse_query(query):
    """Parse user query to extract area and analysis type"""
    query = query.lower().strip()

    # Extract areas mentioned in query
    areas = []
    area_keywords = ['wakad', 'aundh', 'ambegaon budruk', 'akurdi', 'hinjewadi', 'kothrud', 'pimple saudagar']

    for area in area_keywords:
        if area in query:
            areas.append(area.title())

    # Determine analysis type
    analysis_type = 'general'
    if 'price' in query or 'growth' in query:
        analysis_type = 'price'
    elif 'demand' in query:
        analysis_type = 'demand'
    elif 'compare' in query and len(areas) > 1:
        analysis_type = 'comparison'

    return areas, analysis_type

def generate_summary(data, areas, analysis_type):
    """Generate mock LLM summary"""
    if data.empty:
        return "No data available for analysis."

    summaries = []

    if analysis_type == 'price':
        for area in areas:
            area_data = data[data['Area'] == area]
            if not area_data.empty:
                current_price = area_data[area_data['Year'] == area_data['Year'].max()]['Price_per_sqft'].iloc[0]
                growth_rate = ((current_price - area_data[area_data['Year'] == area_data['Year'].min()]['Price_per_sqft'].iloc[0]) /
                             area_data[area_data['Year'] == area_data['Year'].min()]['Price_per_sqft'].iloc[0]) * 100
                summaries.append(f"{area} shows an average price of ₹{current_price:,} per sq ft with {growth_rate:.1f}% growth over the period.")

    elif analysis_type == 'demand':
        for area in areas:
            area_data = data[data['Area'] == area]
            if not area_data.empty:
                avg_demand = area_data['Demand_Index'].mean()
                summaries.append(f"{area} has an average demand index of {avg_demand:.1f}, indicating {'high' if avg_demand > 75 else 'moderate' if avg_demand > 50 else 'low'} market interest.")

    elif analysis_type == 'comparison':
        if len(areas) >= 2:
            comparison_data = []
            for area in areas:
                area_data = data[data['Area'] == area]
                if not area_data.empty:
                    avg_price = area_data['Price_per_sqft'].mean()
                    avg_demand = area_data['Demand_Index'].mean()
                    comparison_data.append((area, avg_price, avg_demand))

            if len(comparison_data) >= 2:
                sorted_by_price = sorted(comparison_data, key=lambda x: x[1], reverse=True)
                summaries.append(f"Price comparison: {sorted_by_price[0][0]} (₹{sorted_by_price[0][1]:,.0f}/sqft) is the most expensive, followed by {sorted_by_price[1][0]} (₹{sorted_by_price[1][1]:,.0f}/sqft).")

    if not summaries:
        if areas:
            area_name = areas[0]
            area_data = data[data['Area'] == area_name]
            if not area_data.empty:
                avg_price = area_data['Price_per_sqft'].mean()
                avg_demand = area_data['Demand_Index'].mean()
                price_trend = "increasing" if area_data['Price_per_sqft'].iloc[-1] > area_data['Price_per_sqft'].iloc[0] else "stable"
                summaries.append(f"{area_name} shows an average price of ₹{avg_price:,.0f} per sq ft with {price_trend} price trends and demand index of {avg_demand:.1f}.")
            else:
                summaries.append("Based on the available data, this area shows steady real estate activity with moderate price appreciation.")
        else:
            summaries.append("Based on the available data, this area shows steady real estate activity with moderate price appreciation.")

    return " ".join(summaries)

def get_chart_data(data, areas, analysis_type):
    """Generate chart data for frontend"""
    if data.empty:
        return {}

    chart_data = {}

    if analysis_type in ['price', 'general']:
        chart_data['price_trend'] = []
        for area in areas:
            area_data = data[data['Area'] == area].sort_values('Year')
            if not area_data.empty:
                chart_data['price_trend'].append({
                    'area': area,
                    'data': [{'year': int(row['Year']), 'price': int(row['Price_per_sqft'])} for _, row in area_data.iterrows()]
                })

    if analysis_type in ['demand', 'general']:
        chart_data['demand_trend'] = []
        for area in areas:
            area_data = data[data['Area'] == area].sort_values('Year')
            if not area_data.empty:
                chart_data['demand_trend'].append({
                    'area': area,
                    'data': [{'year': int(row['Year']), 'demand': int(row['Demand_Index'])} for _, row in area_data.iterrows()]
                })

    return chart_data

@csrf_exempt
@require_http_methods(["POST"])
def analyze_real_estate(request):
    """Main API endpoint for real estate analysis"""
    try:
        data = json.loads(request.body)
        query = data.get('query', '')

        if not query:
            return JsonResponse({'error': 'Query is required'}, status=400)

        # Load data
        df = load_data()
        if df.empty:
            return JsonResponse({'error': 'Data file not found'}, status=500)

        # Parse query
        areas, analysis_type = parse_query(query)

        # If no specific areas found, use all areas
        if not areas:
            areas = df['Area'].unique().tolist()

        # Filter data
        filtered_data = df[df['Area'].isin(areas)]

        # Generate summary
        summary = generate_summary(filtered_data, areas, analysis_type)

        # Generate chart data
        chart_data = get_chart_data(filtered_data, areas, analysis_type)

        # Prepare table data
        table_data = filtered_data.to_dict('records')

        return JsonResponse({
            'summary': summary,
            'chart_data': chart_data,
            'table_data': table_data,
            'areas_analyzed': areas,
            'analysis_type': analysis_type
        })

    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)
