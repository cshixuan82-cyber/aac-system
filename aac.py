
import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
import json
from datetime import datetime
from zoneinfo import ZoneInfo
from io import BytesIO

def get_taiwan_time():
    return datetime.now(ZoneInfo("Asia/Taipei"))

# =====================================
# 1. 網站基本設定
# =====================================

st.set_page_config(
    page_title="AAC 溝通輔助系統",
    page_icon="💬",
    layout="wide"
)

st.markdown("""
<style>
.main-title {
    font-size: 34px;
    font-weight: bold;
    color: #315B73;
    text-align: center;
}
.sub-title {
    text-align: center;
    color: #718493;
    font-size: 16px;
}
div.stButton > button {
    min-height: 65px;
    border-radius: 14px;
    font-size: 19px;
    border: 1px solid #DCE5EA;
}
</style>
""", unsafe_allow_html=True)


# =====================================
# 2. 建立初始溝通資料
# =====================================

communication = {

    "生活需求": [
        {
            "emoji": "💧",
            "phrase": "我想喝水。",
            "response": "好的，我幫你準備水。",
        },
        {
            "emoji": "🚻",
            "phrase": "我想上廁所。",
            "response": "好的，我陪你去廁所。",
        },
        {
            "emoji": "🍱",
            "phrase": "我肚子餓了。",
            "response": "好的，我們確認一下用餐時間。",
        },
        {
            "emoji": "😴",
            "phrase": "我想休息。",
            "response": "好的，你可以先休息一下。",
        },
        {
            "emoji": "🤒",
            "phrase": "我覺得不舒服。",
            "response": "謝謝你告訴我，我們一起確認你的狀況。",
        }
    ],

    "情緒表達": [
        {
            "emoji": "😊",
            "phrase": "我很開心。",
            "response": "很棒！你願意分享開心的感受。",
        },
        {
            "emoji": "😢",
            "phrase": "我覺得難過。",
            "response": "沒關係，我可以陪你聊聊。",
        },
        {
            "emoji": "😠",
            "phrase": "我現在很生氣。",
            "response": "我知道你現在不舒服，我們可以先緩和一下。",
        },
        {
            "emoji": "😨",
            "phrase": "我感到害怕。",
            "response": "沒關係，我會陪伴你。",
        },
        {
            "emoji": "😟",
            "phrase": "我有點緊張。",
            "response": "我們可以慢慢來，不用著急。",
        }
    ],

    "求助與需求": [
        {
            "emoji": "🆘",
            "phrase": "我需要幫忙。",
            "response": "好的，請告訴我需要什麼協助。",
        },
        {
            "emoji": "❓",
            "phrase": "我不會做。",
            "response": "沒關係，我可以示範給你看。",
        },
        {
            "emoji": "🤔",
            "phrase": "我聽不懂。",
            "response": "沒關係，我換一種方式說明。",
        },
        {
            "emoji": "🔁",
            "phrase": "請再說一次。",
            "response": "好的，我再說明一次。",
        },
        {
            "emoji": "✋",
            "phrase": "我想停止這個活動。",
            "response": "好的，我們先停下來，了解你的想法。",
        }
    ],

    "社交互動": [
        {
            "emoji": "👋",
            "phrase": "你好！",
            "response": "你好！很高興見到你。",
        },
        {
            "emoji": "🙏",
            "phrase": "謝謝你。",
            "response": "不客氣！",
        },
        {
            "emoji": "🧩",
            "phrase": "我想一起玩。",
            "response": "好的，我們一起邀請其他同學。",
        },
        {
            "emoji": "🙋",
            "phrase": "我想自己玩。",
            "response": "好的，我尊重你的選擇。",
        },
        {
            "emoji": "🙅",
            "phrase": "我不喜歡這樣。",
            "response": "我知道了，我們可以一起討論。",
        }
    ]
}


# =====================================
# 3. 建立使用者資料
# =====================================

if "selected" not in st.session_state:
    st.session_state.selected = None

if "logs" not in st.session_state:
    st.session_state.logs = []

if "custom_items" not in st.session_state:
    st.session_state.custom_items = []


# =====================================
# 4. 語音朗讀功能
# =====================================

def speak_text(text):

    # 將文字安全地轉換成 JavaScript 字串
    safe_text = json.dumps(
        text, ensure_ascii=False
    ).replace("<", "\\u003c")

    html_code = f"""
    <!DOCTYPE html>
    <html>
    <body>
    <button onclick="speak()"
        style="
        font-size:20px;
        padding:12px 25px;
        border-radius:12px;
        border:1px solid #A9C6D8;
        background:#EAF5FC;
        cursor:pointer;
        ">
        🔊 播放語音
    </button>

    <script>
    function speak() {{

        if (!window.speechSynthesis) {{
            alert("目前瀏覽器不支援語音朗讀。");
            return;
        }}

        window.speechSynthesis.cancel();

        let message = new SpeechSynthesisUtterance(
            {safe_text}
        );

        message.lang = "zh-TW";
        message.rate = 0.85;
        message.pitch = 1;

        window.speechSynthesis.speak(message);
    }}
    </script>
    </body>
    </html>
    """

    components.html(
        html_code,
        height=65
    )


# =====================================
# 5. 溝通選擇功能
# =====================================

def select_message(item, category):

    message = {
        "category": category,
        "emoji": item["emoji"],
        "phrase": item["phrase"],
        "response": item["response"]
    }

    st.session_state.selected = message

    # 建立溝通紀錄
    log = {
        "時間": get_taiwan_time().strftime(
            "%Y-%m-%d %H:%M:%S"
        ),
        "溝通分類": category,
        "圖像": item["emoji"],
        "表達內容": item["phrase"]
    }

    st.session_state.logs.append(log)


# =====================================
# 6. 網站標題
# =====================================

st.markdown(
    '<div class="main-title">💬 我的溝通小幫手</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">點選圖片，讓大家知道你的想法！</div>',
    unsafe_allow_html=True
)

st.divider()


# =====================================
# 7. 建立頁面分頁
# =====================================

tab1, tab2 = st.tabs([
    "🧒 兒童溝通畫面",
    "👩‍🏫 教師管理畫面"
])


# =====================================
# 8. 兒童溝通畫面
# =====================================

with tab1:

    st.subheader("你今天想表達什麼？")

    category = st.selectbox(
        "請選擇溝通類別",
        list(communication.keys())
    )

    # 整合預設選項與教師自訂選項
    items = communication[category].copy()

    for custom in st.session_state.custom_items:
        if custom["category"] == category:
            items.append(custom)

    # 顯示圖片及選項
    columns = st.columns(2)

    for index, item in enumerate(items):

        with columns[index % 2]:

            # 顯示教師上傳的圖片
            if item.get("image") is not None:
                st.image(
                    BytesIO(item["image"]),
                    width=110
                )
            else:
                st.markdown(
                    f"<div style='font-size:55px;"
                    f"text-align:center'>{item['emoji']}</div>",
                    unsafe_allow_html=True
                )

            if st.button(
                item["phrase"],
                key=f"item_{category}_{index}",
                use_container_width=True
            ):
                select_message(item, category)

    st.divider()

    # 顯示選擇結果
    if st.session_state.selected is not None:

        result = st.session_state.selected

        st.subheader("💬 你的表達內容")

        st.success(
            result["emoji"] + "  " + result["phrase"]
        )

        # 語音朗讀
        speak_text(result["phrase"])

        st.subheader("👩‍🏫 教師回應建議")

        st.info(result["response"])

        if st.button("清除目前選擇"):
            st.session_state.selected = None
            st.rerun()

    else:
        st.info("請點選上方圖片或選項，開始表達你的需求。")


# =====================================
# 9. 教師管理畫面
# =====================================

with tab2:

    st.subheader("👩‍🏫 教師個別化設定")

    st.write(
        "教師可以依照兒童的個別需求，"
        "新增溝通選項及圖片。"
    )

    with st.form("add_item_form"):

        new_category = st.selectbox(
            "選擇溝通分類",
            list(communication.keys())
        )

        new_emoji = st.text_input(
            "圖像符號（例如 💧、🍎、🏫）",
            value="⭐"
        )

        new_phrase = st.text_input(
            "兒童表達的句子"
        )

        new_response = st.text_input(
            "教師回應建議"
        )

        new_image = st.file_uploader(
            "上傳溝通圖片（可不填）",
            type=["png", "jpg", "jpeg"]
        )

        submitted = st.form_submit_button(
            "➕ 新增溝通選項"
        )

        if submitted:

            if new_phrase.strip() == "":
                st.warning("請輸入溝通句子！")

            else:

                image_data = None

                if new_image is not None:
                    image_data = new_image.getvalue()

                new_item = {
                    "category": new_category,
                    "emoji": new_emoji,
                    "phrase": new_phrase.strip(),
                    "response": new_response.strip()
                        if new_response.strip()
                        else "謝謝你告訴我，我會協助你。",
                    "image": image_data
                }

                st.session_state.custom_items.append(
                    new_item
                )

                st.success("新增成功！")
                st.rerun()

    st.divider()

    st.subheader("📋 已新增的自訂選項")

    if len(st.session_state.custom_items) > 0:

        for index, item in enumerate(
            st.session_state.custom_items
        ):

            st.write(
                item["emoji"] + " " +
                item["phrase"] +
                "（" + item["category"] + "）"
            )

            if st.button(
                "刪除此選項",
                key=f"delete_{index}"
            ):
                st.session_state.custom_items.pop(index)
                st.rerun()

    else:
        st.caption("目前尚未新增自訂選項。")

    st.divider()

    # =================================
    # 10. 溝通紀錄
    # =================================

    st.subheader("📊 兒童溝通紀錄")

    if len(st.session_state.logs) > 0:

        df = pd.DataFrame(
            st.session_state.logs
        )

        st.dataframe(
            df,
            use_container_width=True
        )

        # 統計各分類使用次數
        st.subheader("溝通分類統計")

        count = df["溝通分類"].value_counts()

        st.bar_chart(count)

        # 匯出 CSV
        csv = df.to_csv(
            index=False
        ).encode("utf-8-sig")

        st.download_button(
            label="📥 下載溝通紀錄 CSV",
            data=csv,
            file_name="AAC_communication_records.csv",
            mime="text/csv"
        )

        if st.button("清除所有溝通紀錄"):
            st.session_state.logs = []
            st.rerun()

    else:
        st.info("目前還沒有溝通紀錄。")

