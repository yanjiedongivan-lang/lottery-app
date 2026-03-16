<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <title>福彩预测工具</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
            background-color: #f8f9fa;
            color: #333;
            line-height: 1.6;
            min-height: 100vh;
            display: flex;
            flex-direction: column;
        }
        .app-container {
            flex: 1;
            max-width: 600px;
            margin: 0 auto;
            background-color: white;
            box-shadow: 0 0 20px rgba(0,0,0,0.1);
            border-radius: 20px;
            overflow: hidden;
            position: relative;
            min-height: 100vh;
        }
        .app-header {
            background: linear-gradient(135deg, #4CAF50, #45a049);
            color: white;
            padding: 20px;
            text-align: center;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            position: sticky;
            top: 0;
            z-index: 100;
        }
        .app-header h1 {
            font-size: 24px;
            font-weight: 600;
        }
        .app-content {
            padding: 20px;
            flex: 1;
        }
        .game-tabs {
            display: flex;
            margin: 0 -20px 20px;
            background-color: #f0f0f0;
        }
        .game-tab {
            flex: 1;
            padding: 15px;
            text-align: center;
            background-color: transparent;
            border: none;
            font-size: 16px;
            font-weight: 500;
            color: #666;
            cursor: pointer;
            transition: all 0.3s ease;
            position: relative;
        }
        .game-tab.active {
            color: #4CAF50;
            font-weight: 600;
        }
        .game-tab.active::after {
            content: '';
            position: absolute;
            bottom: 0;
            left: 0;
            right: 0;
            height: 3px;
            background-color: #4CAF50;
        }
        .game-section {
            display: none;
            animation: fadeIn 0.3s ease;
        }
        .game-section.active {
            display: block;
        }
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }
        .card {
            background-color: white;
            border-radius: 12px;
            padding: 20px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.05);
            margin-bottom: 20px;
        }
        .card h2 {
            font-size: 20px;
            font-weight: 600;
            margin-bottom: 20px;
            color: #333;
        }
        .form-group {
            margin-bottom: 20px;
        }
        label {
            display: block;
            margin-bottom: 8px;
            font-weight: 500;
            color: #555;
        }
        input[type="number"] {
            width: 100%;
            padding: 12px 16px;
            border: 2px solid #e0e0e0;
            border-radius: 8px;
            font-size: 16px;
            transition: border-color 0.3s ease;
        }
        input[type="number"]:focus {
            outline: none;
            border-color: #4CAF50;
        }
        .btn {
            width: 100%;
            padding: 14px;
            border: none;
            border-radius: 8px;
            font-size: 16px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s ease;
            margin-top: 10px;
        }
        .btn-primary {
            background-color: #4CAF50;
            color: white;
        }
        .btn-primary:hover {
            background-color: #45a049;
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(76, 175, 80, 0.3);
        }
        .result {
            margin-top: 20px;
            padding: 20px;
            background-color: #f0f8ff;
            border: 1px solid #e3f2fd;
            border-radius: 12px;
            animation: slideIn 0.4s ease;
        }
        @keyframes slideIn {
            from { opacity: 0; transform: translateX(-10px); }
            to { opacity: 1; transform: translateX(0); }
        }
        .result h3 {
            font-size: 18px;
            font-weight: 600;
            margin-bottom: 15px;
            color: #333;
        }
        .number-item {
            display: flex;
            align-items: center;
            padding: 12px;
            background-color: white;
            border-radius: 8px;
            margin-bottom: 10px;
            box-shadow: 0 1px 4px rgba(0,0,0,0.05);
            transition: transform 0.2s ease;
        }
        .number-item:hover {
            transform: translateY(-2px);
        }
        .number-label {
            font-weight: 500;
            margin-right: 10px;
            color: #666;
            min-width: 80px;
        }
        .number-value {
            font-size: 18px;
            font-weight: 600;
            color: #333;
            flex: 1;
        }
        .app-footer {
            background-color: white;
            padding: 15px 20px;
            border-top: 1px solid #e0e0e0;
            position: sticky;
            bottom: 0;
            box-shadow: 0 -2px 10px rgba(0,0,0,0.05);
        }
        .footer-nav {
            display: flex;
            justify-content: space-around;
        }
        .nav-item {
            display: flex;
            flex-direction: column;
            align-items: center;
            color: #666;
            text-decoration: none;
            font-size: 12px;
            transition: color 0.3s ease;
        }
        .nav-item.active {
            color: #4CAF50;
        }
        .nav-icon {
            font-size: 20px;
            margin-bottom: 4px;
        }
        /* 响应式设计 */
        @media (max-width: 600px) {
            .app-container {
                border-radius: 0;
                min-height: 100vh;
            }
            .app-header {
                padding: 16px;
            }
            .app-header h1 {
                font-size: 20px;
            }
            .app-content {
                padding: 16px;
            }
            .card {
                padding: 16px;
            }
            .card h2 {
                font-size: 18px;
            }
        }
    </style>
</head>
<body>
    <div class="app-container">
        <div class="app-header">
            <h1>福彩预测工具</h1>
        </div>
        
        <div class="app-content">
            <div class="game-tabs">
                <button class="game-tab active" onclick="showGame('3d')">3D玩法</button>
                <button class="game-tab" onclick="showGame('daletou')">大乐透玩法</button>
            </div>
            
            <div id="3d-section" class="game-section active">
                <div class="card">
                    <h2>3D彩票预测</h2>
                    <div class="form-group">
                        <label for="3d-count">预测注数:</label>
                        <input type="number" id="3d-count" min="1" max="10" value="5">
                    </div>
                    <button class="btn btn-primary" onclick="predict3D()">生成预测号码</button>
                </div>
                
                <div id="3d-result" class="result" style="display: none;">
                    <h3>预测结果</h3>
                    <div id="3d-numbers"></div>
                </div>
            </div>
            
            <div id="daletou-section" class="game-section">
                <div class="card">
                    <h2>大乐透彩票预测</h2>
                    <div class="form-group">
                        <label for="daletou-count">预测注数:</label>
                        <input type="number" id="daletou-count" min="1" max="10" value="5">
                    </div>
                    <button class="btn btn-primary" onclick="predictDaLeTou()">生成预测号码</button>
                </div>
                
                <div id="daletou-result" class="result" style="display: none;">
                    <h3>预测结果</h3>
                    <div id="daletou-numbers"></div>
                </div>
            </div>
        </div>
        
        <div class="app-footer">
            <div class="footer-nav">
                <a href="#" class="nav-item active">
                    <div class="nav-icon">🎯</div>
                    <span>预测</span>
                </a>
                <a href="#" class="nav-item">
                    <div class="nav-icon">📊</div>
                    <span>历史</span>
                </a>
                <a href="#" class="nav-item">
                    <div class="nav-icon">⚙️</div>
                    <span>设置</span>
                </a>
            </div>
        </div>
    </div>
    
    <script>
        // 预测工具类
        class Predictor {
            // 生成3D彩票号码
            static generate3DNumbers(count = 5) {
                const results = [];
                for (let i = 0; i < count; i++) {
                    let number = '';
                    for (let j = 0; j < 3; j++) {
                        number += Math.floor(Math.random() * 10);
                    }
                    results.push(number);
                }
                return results;
            }
            
            // 生成大乐透彩票号码
            static generateDaLeTouNumbers(count = 5) {
                const results = [];
                for (let i = 0; i < count; i++) {
                    // 生成前区号码（1-35）
                    const frontNumbers = this.generateUniqueNumbers(1, 35, 5);
                    // 生成后区号码（1-12）
                    const backNumbers = this.generateUniqueNumbers(1, 12, 2);
                    results.push({
                        front: frontNumbers,
                        back: backNumbers
                    });
                }
                return results;
            }
            
            // 生成不重复的随机数
            static generateUniqueNumbers(min, max, count) {
                const numbers = [];
                while (numbers.length < count) {
                    const num = Math.floor(Math.random() * (max - min + 1)) + min;
                    if (!numbers.includes(num)) {
                        numbers.push(num);
                    }
                }
                return numbers.sort((a, b) => a - b);
            }
        }
        
        // 显示游戏类型
        function showGame(game) {
            // 隐藏所有游戏 section
            document.querySelectorAll('.game-section').forEach(section => {
                section.classList.remove('active');
            });
            
            // 显示选中的游戏 section
            document.getElementById(game + '-section').classList.add('active');
            
            // 更新标签状态
            document.querySelectorAll('.game-tab').forEach(tab => {
                tab.classList.remove('active');
            });
            event.currentTarget.classList.add('active');
        }
        
        // 预测3D号码
        function predict3D() {
            const count = parseInt(document.getElementById('3d-count').value) || 5;
            const numbers = Predictor.generate3DNumbers(count);
            
            // 显示结果
            const resultDiv = document.getElementById('3d-result');
            const numbersDiv = document.getElementById('3d-numbers');
            
            numbersDiv.innerHTML = '';
            numbers.forEach((num, index) => {
                const numberItem = document.createElement('div');
                numberItem.className = 'number-item';
                numberItem.innerHTML = `
                    <span class="number-label">第${index + 1}注:</span>
                    <span class="number-value">${num}</span>
                `;
                numbersDiv.appendChild(numberItem);
            });
            
            resultDiv.style.display = 'block';
        }
        
        // 预测大乐透号码
        function predictDaLeTou() {
            const count = parseInt(document.getElementById('daletou-count').value) || 5;
            const numbers = Predictor.generateDaLeTouNumbers(count);
            
            // 显示结果
            const resultDiv = document.getElementById('daletou-result');
            const numbersDiv = document.getElementById('daletou-numbers');
            
            numbersDiv.innerHTML = '';
            numbers.forEach((num, index) => {
                const numberItem = document.createElement('div');
                numberItem.className = 'number-item';
                numberItem.innerHTML = `
                    <span class="number-label">第${index + 1}注:</span>
                    <span class="number-value">前区 ${num.front.join(' ')} | 后区 ${num.back.join(' ')}</span>
                `;
                numbersDiv.appendChild(numberItem);
            });
            
            resultDiv.style.display = 'block';
        }
    </script>
</body>
</html>
