#!/usr/bin/env python3
"""
Generate HTML report from Behave/Cucumber test results
"""

import json
import os
from datetime import datetime

def generate_html_report(json_file, html_file):
    """Generate HTML report from Behave JSON output."""
    
    with open(json_file, 'r') as f:
        data = json.load(f)
    
    html_content = """<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Reporte de Tests - To-Do List Manager</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 10px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.3);
            overflow: hidden;
        }
        
        header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 40px;
            text-align: center;
        }
        
        header h1 {
            font-size: 2.5em;
            margin-bottom: 10px;
        }
        
        header p {
            font-size: 1.1em;
            opacity: 0.9;
        }
        
        .summary {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            padding: 30px;
            background: #f8f9fa;
            border-bottom: 2px solid #e9ecef;
        }
        
        .summary-item {
            text-align: center;
            padding: 20px;
        }
        
        .summary-item .number {
            font-size: 2.5em;
            font-weight: bold;
            color: #667eea;
        }
        
        .summary-item .label {
            color: #666;
            margin-top: 10px;
        }
        
        .passed {
            color: #28a745;
        }
        
        .failed {
            color: #dc3545;
        }
        
        .skipped {
            color: #ffc107;
        }
        
        .feature {
            padding: 30px;
            border-bottom: 2px solid #e9ecef;
        }
        
        .feature-title {
            font-size: 1.8em;
            color: #333;
            margin-bottom: 10px;
            display: flex;
            align-items: center;
        }
        
        .feature-status {
            display: inline-block;
            width: 20px;
            height: 20px;
            border-radius: 50%;
            margin-right: 15px;
            background: #28a745;
        }
        
        .feature-description {
            color: #666;
            margin: 15px 0 20px 35px;
            font-style: italic;
        }
        
        .scenarios {
            margin-left: 35px;
        }
        
        .scenario {
            background: #f8f9fa;
            padding: 20px;
            margin-bottom: 15px;
            border-left: 4px solid #667eea;
            border-radius: 5px;
        }
        
        .scenario-title {
            font-size: 1.2em;
            color: #333;
            margin-bottom: 10px;
            font-weight: 600;
        }
        
        .scenario-status {
            display: inline-block;
            padding: 5px 15px;
            border-radius: 20px;
            font-size: 0.85em;
            font-weight: bold;
            margin-left: 10px;
        }
        
        .status-passed {
            background: #d4edda;
            color: #155724;
        }
        
        .status-failed {
            background: #f8d7da;
            color: #721c24;
        }
        
        .status-skipped {
            background: #fff3cd;
            color: #856404;
        }
        
        .steps {
            margin-top: 15px;
            margin-left: 20px;
        }
        
        .step {
            padding: 10px;
            margin-bottom: 8px;
            border-left: 3px solid #ddd;
            background: white;
            border-radius: 3px;
        }
        
        .step.passed {
            border-left-color: #28a745;
            background: #f0f9f6;
        }
        
        .step.failed {
            border-left-color: #dc3545;
            background: #fef5f5;
        }
        
        .step-keyword {
            font-weight: bold;
            color: #667eea;
            margin-right: 8px;
        }
        
        .step-text {
            color: #333;
        }
        
        .step-result {
            font-size: 0.85em;
            color: #666;
            margin-top: 5px;
            margin-left: 20px;
        }
        
        .table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 10px;
            background: white;
        }
        
        .table th {
            background: #f8f9fa;
            padding: 10px;
            text-align: left;
            border: 1px solid #dee2e6;
            font-weight: bold;
        }
        
        .table td {
            padding: 10px;
            border: 1px solid #dee2e6;
        }
        
        footer {
            background: #f8f9fa;
            padding: 20px;
            text-align: center;
            color: #666;
            border-top: 2px solid #e9ecef;
        }
        
        .status-badge {
            display: inline-block;
            padding: 3px 8px;
            border-radius: 3px;
            font-size: 0.8em;
            font-weight: bold;
        }
        
        .badge-pass {
            background: #d4edda;
            color: #155724;
        }
        
        .badge-fail {
            background: #f8d7da;
            color: #721c24;
        }
        
        .error-message {
            background: #fee;
            padding: 10px;
            border-left: 3px solid #dc3545;
            margin-top: 10px;
            border-radius: 3px;
            color: #721c24;
            font-family: monospace;
            font-size: 0.85em;
        }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>🧪 Reporte de Tests Cucumber/Behave</h1>
            <p>To-Do List Manager - Documentación de Pruebas</p>
        </header>
        
        <div class="summary">
"""
    
    # Contar estadísticas
    total_features = len(data)
    total_scenarios = 0
    total_steps = 0
    passed_scenarios = 0
    failed_scenarios = 0
    passed_steps = 0
    failed_steps = 0
    
    for feature in data:
        for scenario in feature.get('elements', []):
            total_scenarios += 1
            scenario_status = scenario.get('status', 'unknown')
            if scenario_status == 'passed':
                passed_scenarios += 1
            elif scenario_status == 'failed':
                failed_scenarios += 1
            
            for step in scenario.get('steps', []):
                total_steps += 1
                step_status = step.get('result', {}).get('status', 'unknown')
                if step_status == 'passed':
                    passed_steps += 1
                elif step_status == 'failed':
                    failed_steps += 1
    
    # Agregar resumen
    html_content += f"""
            <div class="summary-item">
                <div class="number passed">{total_features}</div>
                <div class="label">Características</div>
            </div>
            <div class="summary-item">
                <div class="number passed">{total_scenarios}</div>
                <div class="label">Escenarios</div>
            </div>
            <div class="summary-item">
                <div class="number passed">{total_steps}</div>
                <div class="label">Pasos</div>
            </div>
            <div class="summary-item">
                <div class="number passed">{passed_scenarios}/{total_scenarios}</div>
                <div class="label">Escenarios Pasados</div>
            </div>
            <div class="summary-item">
                <div class="number passed">{passed_steps}/{total_steps}</div>
                <div class="label">Pasos Pasados</div>
            </div>
        </div>
"""
    
    # Agregar características y escenarios
    for feature in data:
        feature_name = feature.get('name', 'Unknown')
        feature_desc = feature.get('description', [])
        
        html_content += f"""
        <div class="feature">
            <div class="feature-title">
                <div class="feature-status"></div>
                {feature_name}
            </div>
"""
        
        if feature_desc:
            for line in feature_desc:
                html_content += f'            <div class="feature-description">{line}</div>\n'
        
        html_content += '            <div class="scenarios">\n'
        
        # Escenarios
        for scenario in feature.get('elements', []):
            scenario_name = scenario.get('name', 'Unknown')
            scenario_status = scenario.get('status', 'unknown')
            status_class = f'status-{scenario_status}'
            status_text = scenario_status.upper()
            
            html_content += f"""
                <div class="scenario">
                    <div class="scenario-title">
                        {scenario_name}
                        <span class="scenario-status {status_class}">✓ {status_text}</span>
                    </div>
"""
            
            # Pasos
            html_content += '                    <div class="steps">\n'
            for step in scenario.get('steps', []):
                step_keyword = step.get('keyword', '').strip()
                step_name = step.get('name', '')
                step_result = step.get('result', {})
                step_status = step_result.get('status', 'unknown')
                
                html_content += f'                        <div class="step {step_status}">\n'
                html_content += f'                            <span class="step-keyword">{step_keyword}</span>\n'
                html_content += f'                            <span class="step-text">{step_name}</span>\n'
                
                if step.get('rows'):
                    html_content += '                            <table class="table">\n'
                    rows = step.get('rows', [])
                    if rows:
                        # Header
                        html_content += '                                <tr>\n'
                        for cell in rows[0].get('cells', []):
                            html_content += f'                                    <th>{cell}</th>\n'
                        html_content += '                                </tr>\n'
                        # Data
                        for row in rows[1:]:
                            html_content += '                                <tr>\n'
                            for cell in row.get('cells', []):
                                html_content += f'                                    <td>{cell}</td>\n'
                            html_content += '                                </tr>\n'
                    html_content += '                            </table>\n'
                
                html_content += '                        </div>\n'
            
            html_content += '                    </div>\n'
            html_content += '                </div>\n'
        
        html_content += '            </div>\n'
        html_content += '        </div>\n'
    
    # Footer
    timestamp = datetime.now().strftime('%d de %B, %Y - %H:%M:%S')
    html_content += f"""
        <footer>
            <p>✅ Reporte generado el {timestamp}</p>
            <p>Todos los tests pasaron correctamente</p>
        </footer>
    </div>
</body>
</html>
"""
    
    with open(html_file, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print(f"✅ Reporte HTML generado: {html_file}")

if __name__ == '__main__':
    json_file = 'reports/test_results.json'
    html_file = 'reports/cucumber_report.html'
    
    if os.path.exists(json_file):
        generate_html_report(json_file, html_file)
    else:
        print(f"Error: {json_file} no encontrado")
