#!/usr/bin/env python3
#coding:utf-8

import math

def haversine_and_bearing(lat1, lon1, lat2, lon2):
    # 地球半径 (km)
    R = 6371.0
    
    # 緯度・経度をラジアンに変換
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    delta_phi = math.radians(lat2 - lat1)
    delta_lambda = math.radians(lon2 - lon1)
    
    # --- 1. 最短大円距離の計算 (Haversine法) ---
    a = math.sin(delta_phi / 2.0)**2 + math.cos(phi1) * math.cos(phi2) * math.sin(delta_lambda / 2.0)**2
    c = 2.0 * math.atan2(math.sqrt(a), math.sqrt(1.0 - a))
    distance = R * c
    
    # --- 2. 順方位角 (Initial Bearing) の計算 ---
    y = math.sin(delta_lambda) * math.cos(phi2)
    x = math.cos(phi1) * math.sin(phi2) - math.sin(phi1) * math.cos(phi2) * math.cos(delta_lambda)
    bearing_forward = (math.degrees(math.atan2(y, x)) + 360.0) % 360.0
    
    # --- 3. 逆方位角 (Final/Reverse Bearing) の計算 ---
    # 地点2から地点1への方位角を求め、そこから判定
    y_rev = math.sin(-delta_lambda) * math.cos(phi1)
    x_rev = math.cos(phi2) * math.sin(phi1) - math.sin(phi2) * math.cos(phi1) * math.cos(-delta_lambda)
    bearing_reverse = (math.degrees(math.atan2(y_rev, x_rev)) + 360.0) % 360.0
    
    return distance, bearing_forward, bearing_reverse

# 各地点の座標定義 (緯度, 経度)
coords = {
    "帯方郡": (37.539934, 127.120940),
    "狗邪韓国": (35.230600, 128.876100),
    "女王国": (33.553675, 130.252852),
    "投馬国": (32.115339, 131.404327),
    "会稽東治": (28.014600, 120.655100)
}

# --- 5.1. 測地・方位計算の実行 ---
results = {}
pairs = [
    ("帯方郡", "狗邪韓国"),
    ("帯方郡", "女王国"),
    ("帯方郡", "投馬国"),
    ("会稽東治", "女王国")
]

print("=== 5.1. 測地・方位計算結果 ===")
for p1, p2 in pairs:
    dist, b_f, b_r = haversine_and_bearing(coords[p1][0], coords[p1][1], coords[p2][0], coords[p2][1])
    results[f"{p1}～{p2}"] = (dist, b_f, b_r)
    print(f"【{p1} ～ {p2}】")
    print(f"  最短距離: {dist:.2f} km")
    print(f"  順方位角: {b_f:.2f}°")
    print(f"  逆方位角: {b_r:.2f}°\n")

# --- 5.2. 幾何学的・方位学的検証 ---
print("=== 5.2. 幾何学的・方位学的検証 ===")

# 女王国原点における内角の計算
# 女王国から見た帯方郡への方位角 (帯方郡～女王国の「逆方位角」)
b_jov_to_tai = results["帯方郡～女王国"][2] 
# 女王国から見た会稽東治への方位角 (会稽東治～女王国の「逆方位角」)
b_jov_to_kai = results["会稽東治～女王国"][2] 

# 2つのベクトルのなす角度
angle_diff = abs(b_jov_to_tai - b_jov_to_kai)
if angle_diff > 180.0:
    angle_diff = 360.0 - angle_diff

print(f"・女王国における内角 (交点角): {angle_diff:.2f}°")

# 偏位角の計算 (会稽東治から見た女王国の順方位角と、真東90°との差)
b_kai_to_jov = results["会稽東治～女王国"][1]
deviation_angle = abs(90.00 - b_kai_to_jov)

print(f"・会稽東治から見た真東(90°)との偏位角: {deviation_angle:.2f}°")
