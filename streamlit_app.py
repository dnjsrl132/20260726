import streamlit as st
from datetime import datetime

# 페이지 설정
st.set_page_config(page_title="여행 블로그", page_icon="✈️", layout="wide")

# 여행 블로그 데이터
travel_posts = [
    {
        "title": "서울의 숨은 명소들",
        "location": "서울",
        "category": "도시",
        "date": "2026-07-15",
        "description": "서울의 북촌 한옥마을, 인사동, 그리고 강남역 주변의 숨겨진 카페들을 소개합니다.",
        "content": "서울에서 관광객들이 잘 모르는 진짜 명소들을 찾아다녔습니다. 북촌 한옥마을의 전통과 현대가 어우러진 분위기는 정말 특별했습니다. 인사동의 오래된 찻집들과 화랑들도 방문할 가치가 있습니다.",
        "rating": 5,
        "emoji": "🏯"
    },
    {
        "title": "제주도 자연 여행",
        "location": "제주도",
        "category": "자연",
        "date": "2026-06-20",
        "description": "한라산 트레킹과 해변에서의 일출 감상, 그리고 신비로운 용머리 해안을 방문했습니다.",
        "content": "제주도의 자연은 정말 경이로웠습니다. 한라산에서의 트레킹은 힘들었지만 정상에서의 경치는 모든 고통을 보상해주었습니다. 새벽 해변에서의 일출은 인생 최고의 순간이었습니다.",
        "rating": 5,
        "emoji": "🏔️"
    },
    {
        "title": "경주 문화유산 탐방",
        "location": "경주",
        "category": "역사",
        "date": "2026-05-10",
        "description": "석굴암, 불국사, 안압지 등 신라의 문화유산을 둘러보며 한국 역사를 배웠습니다.",
        "content": "경주는 한국 역사의 살아있는 박물관입니다. 석굴암의 섬세한 조각들, 불국사의 장엄함, 그리고 안압지의 고즈넉함이 신라의 영광을 보여줍니다.",
        "rating": 5,
        "emoji": "🏛️"
    },
    {
        "title": "부산 해변 휴양",
        "location": "부산",
        "category": "휴양",
        "date": "2026-04-25",
        "description": "해운대 해변에서의 여유로운 시간, 감천 문화마을의 색색의 집들, 그리고 자갈치 시장의 활기를 즐겼습니다.",
        "content": "부산은 대도시의 에너지와 자연이 어우러진 곳입니다. 해운대에서 파도를 바라보며 휴식을 취하고, 감천 마을의 골목을 거닐며 사진을 많이 찍었습니다.",
        "rating": 4,
        "emoji": "🏖️"
    },
    {
        "title": "남이섬 사계절 체험",
        "location": "남이섬",
        "category": "도시",
        "date": "2026-03-15",
        "description": "영화 촬영지로 유명한 남이섬에서의 독특한 경험과 예술 작품들을 감상했습니다.",
        "content": "남이섬은 자연과 예술이 어우러진 특별한 장소입니다. 드라마와 영화의 촬영지를 돌아보며 그 장면들을 재현해보는 재미는 정말 특별했습니다.",
        "rating": 4,
        "emoji": "🎬"
    },
    {
        "title": "전주 한옥마을 미식 여행",
        "location": "전주",
        "category": "음식",
        "date": "2026-02-28",
        "description": "전주 비빔밥, 전주 한우, 그리고 한옥마을에서의 맛있는 간식들을 맛보며 즐거운 하루를 보냈습니다.",
        "content": "전주는 음식의 도시입니다. 정통 비빔밥의 맛은 상상을 뛰어넘었고, 한옥 카페에서 즐기는 디저트도 정말 맛있었습니다.",
        "rating": 5,
        "emoji": "🍜"
    }
]

# 사이드바 네비게이션
st.sidebar.title("✈️ 여행 블로그")
page = st.sidebar.radio("메뉴", ["🏠 홈", "📝 모든 포스트", "🔍 검색", "📊 통계"])

if page == "🏠 홈":
    # 홈페이지
    st.title("✈️ 나의 여행 블로그")
    st.markdown("### 세상을 여행하며 기록하는 이야기들")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("방문한 장소", len(set(p["location"] for p in travel_posts)))
    with col2:
        st.metric("작성한 포스트", len(travel_posts))
    with col3:
        avg_rating = sum(p["rating"] for p in travel_posts) / len(travel_posts)
        st.metric("평균 만족도", f"{avg_rating:.1f}/5.0")
    
    st.markdown("---")
    st.markdown("### 📌 최근 포스트")
    
    # 최근 3개 포스트 표시
    for post in travel_posts[:3]:
        with st.container():
            col1, col2 = st.columns([1, 3])
            with col1:
                st.write(f"## {post['emoji']}")
            with col2:
                st.markdown(f"### {post['title']}")
                st.markdown(f"📍 **{post['location']}** | 📅 {post['date']}")
                st.write(post['description'])
            st.divider()

elif page == "📝 모든 포스트":
    # 모든 포스트 페이지
    st.title("📝 모든 포스트")
    
    # 카테고리 필터
    categories = ["전체"] + list(set(p["category"] for p in travel_posts))
    selected_category = st.selectbox("카테고리로 필터링:", categories)
    
    if selected_category == "전체":
        filtered_posts = travel_posts
    else:
        filtered_posts = [p for p in travel_posts if p["category"] == selected_category]
    
    st.markdown(f"### 💫 {len(filtered_posts)}개의 포스트를 찾았습니다")
    st.markdown("---")
    
    # 포스트 표시
    for idx, post in enumerate(filtered_posts):
        with st.expander(f"{post['emoji']} {post['title']}", expanded=False):
            col1, col2 = st.columns([1, 2])
            with col1:
                st.write(f"**위치:** {post['location']}")
                st.write(f"**카테고리:** {post['category']}")
                st.write(f"**날짜:** {post['date']}")
                st.write(f"**별점:** {'⭐' * post['rating']}")
            with col2:
                st.write(f"**설명:** {post['description']}")
            st.markdown("---")
            st.write(f"**본문:** {post['content']}")

elif page == "🔍 검색":
    # 검색 페이지
    st.title("🔍 포스트 검색")
    
    search_query = st.text_input("검색어를 입력하세요:")
    search_type = st.radio("검색 범위:", ["제목", "위치", "전체"])
    
    if search_query:
        results = []
        for post in travel_posts:
            if search_type == "제목":
                if search_query.lower() in post["title"].lower():
                    results.append(post)
            elif search_type == "위치":
                if search_query.lower() in post["location"].lower():
                    results.append(post)
            else:  # 전체
                if (search_query.lower() in post["title"].lower() or 
                    search_query.lower() in post["location"].lower() or
                    search_query.lower() in post["description"].lower()):
                    results.append(post)
        
        st.markdown(f"### 🔎 검색 결과: {len(results)}개")
        
        if results:
            for post in results:
                st.markdown(f"### {post['emoji']} {post['title']}")
                st.write(f"📍 {post['location']} | 📅 {post['date']}")
                st.write(post['description'])
                st.markdown("---")
        else:
            st.info("검색 결과가 없습니다.")
    else:
        st.info("검색어를 입력해주세요.")

elif page == "📊 통계":
    # 통계 페이지
    st.title("📊 여행 통계")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🏙️ 위치별 방문 횟수")
        location_counts = {}
        for post in travel_posts:
            location_counts[post["location"]] = location_counts.get(post["location"], 0) + 1
        st.bar_chart(location_counts)
    
    with col2:
        st.markdown("### 📂 카테고리별 포스트")
        category_counts = {}
        for post in travel_posts:
            category_counts[post["category"]] = category_counts.get(post["category"], 0) + 1
        st.pie_chart(category_counts)
    
    st.divider()
    
    st.markdown("### ⭐ 만족도 분포")
    rating_counts = {}
    for post in travel_posts:
        rating_counts[post["rating"]] = rating_counts.get(post["rating"], 0) + 1
    
    for rating in sorted(rating_counts.keys(), reverse=True):
        st.write(f"{'⭐' * rating}: {rating_counts[rating]}개 포스트")
    
    st.divider()
    
    st.markdown("### 📈 방문 시간대")
    dates = [p["date"] for p in travel_posts]
    st.write(f"첫 방문: {min(dates)}")
    st.write(f"최근 방문: {max(dates)}")
    st.write(f"총 방문 기간: {(datetime.fromisoformat(max(dates)) - datetime.fromisoformat(min(dates))).days}일")
