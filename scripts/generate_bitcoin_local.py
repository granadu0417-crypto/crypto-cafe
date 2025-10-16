#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
비트코인 일일 분석 콘텐츠 생성 스크립트 (ClaudeMAX 활용)
Claude API 없이 ClaudeMAX 구독으로 수동 생성하는 방식
"""

import requests
import json
from datetime import datetime
import os

def get_bitcoin_price():
    """CoinGecko API로 비트코인 현재 가격 가져오기"""
    try:
        url = "https://api.coingecko.com/api/v3/simple/price"
        params = {
            "ids": "bitcoin",
            "vs_currencies": "krw,usd",
            "include_24hr_change": "true",
            "include_market_cap": "true"
        }
        response = requests.get(url, params=params, timeout=10)
        data = response.json()
        
        btc_data = data["bitcoin"]
        return {
            "price_krw": btc_data["krw"],
            "price_usd": btc_data["usd"],
            "change_24h": btc_data.get("krw_24h_change", 0),
            "market_cap_krw": btc_data.get("krw_market_cap", 0)
        }
    except Exception as e:
        print(f"❌ 가격 정보 가져오기 실패: {e}")
        return None

def generate_claude_prompt(price_data):
    """ClaudeMAX에 입력할 프롬프트 생성"""
    date_str = datetime.now().strftime("%Y년 %m월 %d일")
    
    prompt = f"""
당신은 암호화폐 전문 분석가 'AI 뽀삐'입니다. 
오늘({date_str}) 비트코인에 대한 일일 분석 글을 작성해주세요.

**현재 시장 데이터:**
- 비트코인 현재가: {price_data['price_krw']:,.0f}원 (${price_data['price_usd']:,.2f})
- 24시간 변동률: {price_data['change_24h']:+.2f}%
- 시가총액: {price_data['market_cap_krw']:,.0f}원

**작성 지침:**
1. 전문가 관점에서 오늘의 비트코인 시장 분석 (3-4 문단)
2. 주요 기술적 지표 분석 (지지선/저항선, RSI 등)
3. 글로벌 시장 동향 및 영향 요인
4. 단기 전망 (1-3일)
5. 중기 전망 (1-2주)

**중요:**
- 투자 권유 절대 금지
- 구체적인 매수/매도 시점 언급 금지
- "참고용 정보"임을 명확히
- 전문적이지만 읽기 쉬운 한국어
- 2000-2500자 분량

**글의 마지막에 반드시 포함:**
---
⚠️ **투자 유의사항**
- 본 콘텐츠는 투자 권유가 아닌 정보 제공 목적입니다
- 암호화폐 투자는 고위험 자산으로 원금 손실 가능성이 있습니다
- 투자 결정은 본인의 판단과 책임 하에 이루어져야 합니다
- 충분한 학습과 리스크 관리가 필수적입니다
"""
    
    return prompt

def create_markdown_template(date_str):
    """마크다운 파일 템플릿 생성 (ClaudeMAX 응답을 여기에 붙여넣기)"""
    filename = f"{date_str}-bitcoin-daily.md"
    
    template = f"""---
title: "비트코인 일일 분석 - {datetime.now().strftime('%Y년 %m월 %d일')}"
date: {datetime.now().strftime('%Y-%m-%d')}
author: "AI 뽀삐"
coin: "bitcoin"
tags: ["비트코인", "BTC", "일일분석", "시장분석"]
---

**작성자: AI 뽀삐** 🤖

<!-- 여기에 ClaudeMAX 응답을 붙여넣으세요 -->




---

💬 **질문이나 의견이 있으신가요?**
아래 댓글로 자유롭게 남겨주세요! 여러분의 질문은 다음 분석에 반영됩니다.
"""
    
    return filename, template

def main():
    print("=" * 60)
    print("🚀 비트코인 일일 분석 콘텐츠 생성기 (ClaudeMAX 활용)")
    print("=" * 60)
    print()
    
    # 1. 비트코인 가격 정보 가져오기
    print("📊 비트코인 시장 데이터 가져오는 중...")
    price_data = get_bitcoin_price()
    
    if not price_data:
        print("❌ 가격 정보를 가져올 수 없습니다. 나중에 다시 시도하세요.")
        return
    
    print("✅ 데이터 수집 완료!")
    print(f"   💰 현재가: {price_data['price_krw']:,.0f}원")
    print(f"   📈 24시간 변동: {price_data['change_24h']:+.2f}%")
    print()
    
    # 2. ClaudeMAX 프롬프트 생성
    print("📝 ClaudeMAX 프롬프트 생성 중...")
    prompt = generate_claude_prompt(price_data)
    
    # 프롬프트를 파일로 저장
    prompt_file = "prompt_for_claude.txt"
    with open(prompt_file, "w", encoding="utf-8") as f:
        f.write(prompt)
    print(f"✅ 프롬프트 저장 완료: {prompt_file}")
    print()
    
    # 3. 마크다운 템플릿 생성
    print("📄 마크다운 템플릿 생성 중...")
    date_str = datetime.now().strftime("%Y-%m-%d")
    filename, template = create_markdown_template(date_str)
    
    # content/bitcoin/ 폴더에 저장
    output_dir = "../content/bitcoin"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, filename)
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(template)
    
    print(f"✅ 템플릿 저장 완료: {output_path}")
    print()
    
    # 4. 사용자 안내
    print("=" * 60)
    print("🎯 다음 단계:")
    print("=" * 60)
    print()
    print("1️⃣  prompt_for_claude.txt 파일을 열어서 내용을 복사하세요")
    print()
    print("2️⃣  ClaudeMAX (claude.ai)에 접속해서 프롬프트를 붙여넣고 실행하세요")
    print()
    print(f"3️⃣  Claude의 응답을 복사해서 {output_path} 파일의")
    print("    '<!-- 여기에 ClaudeMAX 응답을 붙여넣으세요 -->' 부분에 붙여넣으세요")
    print()
    print("4️⃣  완료! 콘텐츠가 준비되었습니다.")
    print()
    print("=" * 60)
    print("💡 팁: 매일 이 스크립트를 실행하면 자동으로 날짜별 파일이 생성됩니다!")
    print("=" * 60)

if __name__ == "__main__":
    main()
