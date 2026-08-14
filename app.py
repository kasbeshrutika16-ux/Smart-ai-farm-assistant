import streamlit as st
import numpy as np
import pandas as pd
import pickle
import os


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Smart AI Farm Assistant",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# CUSTOM THEME
# ============================================================

st.markdown("""
<style>

    /* Main application background */
    .stApp {
        background-color: #f5faf7;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background-color: #123d2b;
    }

    /* Sidebar text */
    section[data-testid="stSidebar"] * {
        color: white;
    }

    /* Sidebar title */
    section[data-testid="stSidebar"] h1 {
        color: white;
    }

    /* Main headings */
    h1 {
        color: #155d3a;
        font-weight: 800;
    }

    h2 {
        color: #176b43;
        font-weight: 700;
    }

    h3 {
        color: #176b43;
    }

    /* Buttons */
    .stButton > button {
        border-radius: 10px;
        font-weight: 600;
        border: 1px solid #2e8b57;
    }

    .stButton > button:hover {
        border-color: #155d3a;
    }

    /* Metric cards */
    div[data-testid="stMetric"] {
        background-color: white;
        padding: 18px;
        border-radius: 15px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.08);
    }

    /* Info / success boxes */
    .stAlert {
        border-radius: 12px;
    }

</style>
""", unsafe_allow_html=True)


# ============================================================
# FARMING TIPS
# ============================================================

tips = {

    "rice": """
🌾 **Rice Farming Tips**

• Maintain suitable water availability in the field.  
• Use nitrogen-rich fertilizer when required.  
• Suitable temperature is generally around 20–35°C.  
• Harvest according to crop maturity.
""",

    "maize": """
🌽 **Maize Farming Tips**

• Use well-drained soil.  
• Provide sufficient sunlight.  
• Irrigate regularly according to soil conditions.  
• Maintain proper nutrient levels.
""",

    "wheat": """
🌾 **Wheat Farming Tips**

• Cool climate is generally suitable.  
• Avoid waterlogging.  
• Use balanced fertilizer.  
• Monitor irrigation carefully.
""",

    "cotton": """
🌱 **Cotton Farming Tips**

• Warm climate is suitable.  
• Maintain appropriate potassium levels.  
• Irrigate according to crop requirements.  
• Monitor plants for pests and diseases.
""",

    "banana": """
🍌 **Banana Farming Tips**

• Requires fertile soil.  
• Maintain regular water availability.  
• Add organic matter when appropriate.  
• Provide proper drainage.
""",

    "chickpea": """
🌱 **Chickpea Farming Tips**

• Prefer well-drained soil.  
• Avoid excessive irrigation.  
• Maintain suitable soil fertility.  
• Monitor plants for disease.
""",

    "kidneybeans": """
🌱 **Kidney Beans Farming Tips**

• Use well-drained soil.  
• Avoid waterlogging.  
• Maintain appropriate moisture.  
• Provide adequate sunlight.
""",

    "pigeonpeas": """
🌱 **Pigeon Pea Farming Tips**

• Suitable for warm conditions.  
• Avoid excessive waterlogging.  
• Maintain soil fertility.  
• Monitor crop growth regularly.
""",

    "mango": """
🥭 **Mango Farming Tips**

• Requires good sunlight.  
• Use well-drained soil.  
• Provide irrigation during dry periods.  
• Maintain appropriate nutrients.
""",

    "grapes": """
🍇 **Grape Farming Tips**

• Require good sunlight.  
• Provide proper support for vines.  
• Maintain good drainage.  
• Monitor plants regularly.
""",

    "apple": """
🍎 **Apple Farming Tips**

• Suitable climate depends on variety.  
• Require good drainage.  
• Maintain adequate nutrients.  
• Regularly monitor plant health.
""",

    "orange": """
🍊 **Orange Farming Tips**

• Require adequate sunlight.  
• Maintain soil moisture.  
• Good drainage is important.  
• Monitor plants for pests and diseases.
""",

    "papaya": """
🍈 **Papaya Farming Tips**

• Requires fertile and well-drained soil.  
• Avoid waterlogging.  
• Provide adequate sunlight.  
• Maintain regular irrigation.
""",

    "coconut": """
🥥 **Coconut Farming Tips**

• Requires warm conditions.  
• Maintain sufficient moisture.  
• Good drainage is important.  
• Add nutrients according to soil requirements.
""",

    "coffee": """
☕ **Coffee Farming Tips**

• Requires suitable temperature and rainfall.  
• Partial shade can be useful depending on variety.  
• Maintain soil fertility.  
• Monitor plants regularly.
""",

    "jute": """
🌿 **Jute Farming Tips**

• Requires adequate moisture.  
• Warm and humid conditions are generally suitable.  
• Maintain soil fertility.  
• Harvest at the appropriate stage.
"""
}


# ============================================================
# LOAD TRAINED MODEL
# ============================================================

MODEL_PATH = "models/crop_model.pkl"

try:

    with open(MODEL_PATH, "rb") as file:
        model = pickle.load(file)

    model_loaded = True

except Exception as e:

    model = None
    model_loaded = False


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.title("🌾 Smart AI Farm")

    st.caption("Intelligent Agriculture Assistant")

    st.markdown("---")

    page = st.radio(
        "🌱 Navigation",
        [
            "🏠 Home",
            "🌱 Crop Recommendation",
            "🌾 Yield Prediction",
            "🧪 Fertilizer",
            "🍃 Disease Detection",
            "☁ Weather",
            "🤖 AI Chatbot",
            "📊 Dashboard"
        ]
    )

    st.markdown("---")

    st.caption("AI • Agriculture • Technology")

    st.caption("Smart Farming for a Better Future 🌱")


# ============================================================
# HOME PAGE
# ============================================================

if page == "🏠 Home":

    st.title("🌾 Smart AI Farm Assistant")

    st.subheader(
        "Intelligent technology for smarter agricultural decisions."
    )

    st.write(
        "Analyze crops, soil, weather and farming needs "
        "from one simple platform."
    )

    st.success("🌱 Welcome to Smart Farming!")

    st.markdown("---")

    # Project statistics
    st.header("📊 Project at a Glance")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "🌱 Crop Classes",
            "22"
        )

    with col2:
        st.metric(
            "📋 Input Parameters",
            "7"
        )

    with col3:
        st.metric(
            "🎯 Model Accuracy",
            "99.32%"
        )

    with col4:
        st.metric(
            "📚 Dataset Records",
            "2200"
        )

    st.markdown("---")

    # Modules
    st.header("🚀 Available Modules")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.info("🌱 Crop Recommendation")

        st.write(
            "AI-based crop selection using "
            "soil and environmental parameters."
        )

    with col2:

        st.info("🌾 Yield Prediction")

        st.write(
            "Estimate expected agricultural yield "
            "using crop and farm parameters."
        )

    with col3:

        st.info("🧪 Fertilizer Recommendation")

        st.write(
            "Basic fertilizer suggestions based "
            "on NPK values."
        )

    col4, col5, col6 = st.columns(3)

    with col4:

        st.info("🍃 Disease Detection")

        st.write(
            "Upload a plant leaf image for "
            "basic image analysis."
        )

    with col5:

        st.info("☁ Weather")

        st.write(
            "Check weather-related information "
            "for farming decisions."
        )

    with col6:

        st.info("🤖 AI Chatbot")

        st.write(
            "Get simple answers to common "
            "agriculture-related questions."
        )

    st.markdown("---")

    st.header("🛠 Technologies Used")

    tech_col1, tech_col2, tech_col3, tech_col4 = st.columns(4)

    with tech_col1:
        st.write("🐍 **Python**")

    with tech_col2:
        st.write("🧠 **Scikit-Learn**")

    with tech_col3:
        st.write("📊 **Pandas & NumPy**")

    with tech_col4:
        st.write("🌐 **Streamlit**")


# ============================================================
# CROP RECOMMENDATION
# ============================================================

elif page == "🌱 Crop Recommendation":

    st.title("🌱 Crop Recommendation")

    st.write(
        "Enter soil and weather parameters to get an AI-based "
        "crop recommendation."
    )

    if not model_loaded:

        st.error(
            "❌ Crop model could not be loaded. "
            "Please check models/crop_model.pkl."
        )

    else:

        col1, col2, col3 = st.columns(3)

        with col1:

            N = st.number_input(
                "Nitrogen (N)",
                min_value=0,
                max_value=150,
                value=50
            )

        with col2:

            P = st.number_input(
                "Phosphorus (P)",
                min_value=0,
                max_value=150,
                value=50
            )

        with col3:

            K = st.number_input(
                "Potassium (K)",
                min_value=0,
                max_value=150,
                value=50
            )

        col4, col5, col6, col7 = st.columns(4)

        with col4:

            temperature = st.number_input(
                "Temperature (°C)",
                value=25.0
            )

        with col5:

            humidity = st.number_input(
                "Humidity (%)",
                value=70.0
            )

        with col6:

            ph = st.number_input(
                "Soil pH",
                value=6.5
            )

        with col7:

            rainfall = st.number_input(
                "Rainfall (mm)",
                value=100.0
            )

        st.markdown("---")

        if st.button(
            "🌱 Predict Best Crop",
            use_container_width=True
        ):

            # IMPORTANT:
            # DataFrame keeps feature names consistent
            # with model training.

            input_data = pd.DataFrame(
                [[
                    N,
                    P,
                    K,
                    temperature,
                    humidity,
                    ph,
                    rainfall
                ]],
                columns=[
                    "N",
                    "P",
                    "K",
                    "temperature",
                    "humidity",
                    "ph",
                    "rainfall"
                ]
            )

            # Prediction
            prediction = model.predict(input_data)

            crop = prediction[0]

            # Confidence
            try:

                probabilities = model.predict_proba(
                    input_data
                )

                confidence_score = round(
                    max(probabilities[0]) * 100,
                    2
                )

            except Exception:

                confidence_score = None

            st.success(
                "✅ AI Prediction Completed Successfully!"
            )

            st.markdown("---")

            st.header("🌾 AI Prediction Result")

            result_col1, result_col2 = st.columns(2)

            with result_col1:

                st.metric(
                    "🌱 Recommended Crop",
                    crop.capitalize()
                )

                if confidence_score is not None:

                    st.metric(
                        "⭐ AI Confidence",
                        f"{confidence_score}%"
                    )

            with result_col2:

                image_path = f"images/{crop}.jpg"

                if os.path.exists(image_path):

                    st.image(
                        image_path,
                        width=350,
                        caption=f"Recommended Crop: {crop.capitalize()}"
                    )

                else:

                    st.info(
                        f"📷 Image not available for "
                        f"{crop.capitalize()}."
                    )

            st.markdown("---")

            st.info(
                "🤖 Model Used: Random Forest Classifier"
            )

            st.header("💡 Farming Tips")

            st.info(
                tips.get(
                    crop,
                    "No specific farming tips are available "
                    "for this crop."
                )
            )

            if confidence_score is not None:

                if confidence_score >= 80:

                    st.success(
                        f"🟢 High model confidence: "
                        f"{confidence_score}%"
                    )

                elif confidence_score >= 60:

                    st.warning(
                        f"🟡 Moderate model confidence: "
                        f"{confidence_score}%"
                    )

                else:

                    st.warning(
                        f"🟠 Lower model confidence: "
                        f"{confidence_score}%. "
                        "Consider checking the input values."
                    )


# ============================================================
# YIELD PREDICTION
# ============================================================

elif page == "🌾 Yield Prediction":

    st.title("🌾 Yield Prediction")

    st.write(
        "Enter basic farm information to estimate agricultural yield."
    )

    col1, col2 = st.columns(2)

    with col1:

        area = st.number_input(
            "🌱 Farm Area (hectares)",
            min_value=0.1,
            value=1.0,
            step=0.1
        )

        crop = st.selectbox(
            "🌾 Select Crop",
            [
                "Rice",
                "Maize",
                "Wheat",
                "Cotton",
                "Banana",
                "Chickpea"
            ]
        )

    with col2:

        rainfall_yield = st.number_input(
            "☁ Rainfall (mm)",
            min_value=0.0,
            value=100.0
        )

        soil_quality = st.slider(
            "🌱 Soil Quality",
            min_value=1,
            max_value=10,
            value=7
        )

    st.markdown("---")

    if st.button(
        "🌾 Estimate Yield",
        use_container_width=True
    ):

        # Educational estimation logic
        base_yield = {
            "Rice": 3.5,
            "Maize": 4.0,
            "Wheat": 3.2,
            "Cotton": 2.0,
            "Banana": 20.0,
            "Chickpea": 1.8
        }

        base = base_yield[crop]

        soil_factor = soil_quality / 7

        rainfall_factor = min(
            1.2,
            max(
                0.7,
                rainfall_yield / 100
            )
        )

        estimated_yield = (
            area
            * base
            * soil_factor
            * rainfall_factor
        )

        st.success(
            "✅ Yield estimation completed!"
        )

        st.metric(
            "🌾 Estimated Yield",
            f"{estimated_yield:.2f} tonnes"
        )

        st.info(
            "ℹ️ This is an educational estimation model. "
            "Actual yield depends on crop variety, soil, "
            "weather, irrigation, pests and farm management."
        )


# ============================================================
# FERTILIZER RECOMMENDATION
# ============================================================

elif page == "🧪 Fertilizer":

    st.title("🧪 Fertilizer Recommendation")

    st.write(
        "Enter your soil nutrient values to get a basic "
        "fertilizer suggestion."
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        nitrogen = st.number_input(
            "Nitrogen (N)",
            min_value=0,
            max_value=150,
            value=50
        )

    with col2:

        phosphorus = st.number_input(
            "Phosphorus (P)",
            min_value=0,
            max_value=150,
            value=50
        )

    with col3:

        potassium = st.number_input(
            "Potassium (K)",
            min_value=0,
            max_value=150,
            value=50
        )

    st.markdown("---")

    if st.button(
        "🧪 Recommend Fertilizer",
        use_container_width=True
    ):

        recommendations = []

        if nitrogen < 50:

            recommendations.append(
                "🌱 Nitrogen is low → "
                "Consider a nitrogen-rich fertilizer."
            )

        if phosphorus < 40:

            recommendations.append(
                "🌿 Phosphorus is low → "
                "Consider a phosphorus-rich fertilizer."
            )

        if potassium < 40:

            recommendations.append(
                "🍃 Potassium is low → "
                "Consider a potassium-rich fertilizer."
            )

        if not recommendations:

            recommendations.append(
                "✅ NPK levels look reasonably balanced."
            )

        st.success(
            "🧪 Fertilizer Analysis Completed"
        )

        st.header("📋 Recommendation")

        for recommendation in recommendations:

            st.write(recommendation)

        st.info(
            "⚠️ This is an educational recommendation "
            "based on NPK values. For actual fertilizer "
            "application, soil-test results and local "
            "agricultural guidance should be considered."
        )


# ============================================================
# DISEASE DETECTION
# ============================================================

elif page == "🍃 Disease Detection":

    st.title("🍃 Plant Disease Detection")

    st.write(
        "Upload a plant leaf image for basic image analysis."
    )

    uploaded_file = st.file_uploader(
        "📷 Upload Leaf Image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file is not None:

        st.image(
            uploaded_file,
            caption="Uploaded Leaf Image",
            width=400
        )

        st.success(
            "✅ Image uploaded successfully!"
        )

        if st.button(
            "🔍 Analyze Leaf",
            use_container_width=True
        ):

            st.info(
                "🤖 Image analysis module is ready."
            )

            st.warning(
                "⚠️ Disease prediction model is not "
                "trained yet. This version demonstrates "
                "image upload and analysis."
            )

            st.write(
                "For a complete disease classifier, "
                "a labeled plant-disease image dataset "
                "and trained CNN/transfer-learning model "
                "would be required."
            )

    else:

        st.info(
            "👆 Please upload a clear image of a plant leaf."
        )


# ============================================================
# WEATHER
# ============================================================

elif page == "☁ Weather":

    st.title("☁ Weather Information")

    st.write(
        "Enter a location to view basic weather-related "
        "farming guidance."
    )

    city = st.text_input(
        "📍 Enter City",
        placeholder="Example: Pune"
    )

    if st.button(
        "☁ Check Weather",
        use_container_width=True
    ):

        if city.strip():

            st.success(
                f"Weather module activated for {city}."
            )

            st.info(
                "🌦️ Live weather API integration can be "
                "connected here. Current version provides "
                "the application interface."
            )

            st.write("### 🌱 Farming Considerations")

            st.write(
                "• Check rainfall before irrigation."
            )

            st.write(
                "• Monitor temperature for crop stress."
            )

            st.write(
                "• Avoid unnecessary irrigation during heavy rainfall."
            )

            st.write(
                "• Monitor humidity for possible disease risk."
            )

        else:

            st.warning(
                "Please enter a city name."
            )


# ============================================================
# AI CHATBOT
# ============================================================

elif page == "🤖 AI Chatbot":

    st.title("🤖 AI Farming Assistant")

    st.write(
        "Ask a basic agriculture-related question."
    )

    user_question = st.text_input(
        "💬 Your Question",
        placeholder="Example: What are some rice farming tips?"
    )

    if st.button(
        "🤖 Ask Assistant",
        use_container_width=True
    ):

        question = user_question.lower()

        if "rice" in question:

            st.success(
                "🌾 Rice generally requires suitable "
                "water availability, appropriate nutrients "
                "and suitable temperature conditions."
            )

        elif "fertilizer" in question:

            st.info(
                "🧪 Fertilizer requirements depend on soil "
                "test results and crop requirements. "
                "The Fertilizer module can provide a basic "
                "NPK-based suggestion."
            )

        elif "disease" in question:

            st.info(
                "🍃 You can upload a plant leaf image "
                "in the Disease Detection module."
            )

        elif "crop" in question:

            st.info(
                "🌱 Use the Crop Recommendation module "
                "and enter N, P, K, temperature, humidity, "
                "pH and rainfall values."
            )

        elif "weather" in question:

            st.info(
                "☁ Weather conditions such as temperature, "
                "rainfall and humidity can influence farming decisions."
            )

        else:

            st.info(
                "🤖 I can help with crop recommendation, "
                "fertilizer, weather, disease detection "
                "and general farming questions."
            )


# ============================================================
# DASHBOARD
# ============================================================

elif page == "📊 Dashboard":

    st.title("📊 Smart Farm Dashboard")

    st.write(
        "Overview of the Smart AI Farm Assistant project."
    )

    st.markdown("---")

    # Main metrics
    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            "🌱 Crop Classes",
            "22"
        )

    with col2:

        st.metric(
            "📚 Dataset Records",
            "2200"
        )

    with col3:

        st.metric(
            "🎯 Model Accuracy",
            "99.32%"
        )

    with col4:

        st.metric(
            "🧠 ML Algorithm",
            "Random Forest"
        )

    st.markdown("---")

    st.header("📋 Dataset Information")

    dataset_info = pd.DataFrame({

        "Parameter": [
            "Dataset Size",
            "Number of Features",
            "Target Variable",
            "Training Samples",
            "Testing Samples",
            "Algorithm"
        ],

        "Value": [
            "2200 records",
            "7",
            "Crop Label",
            "1760",
            "440",
            "Random Forest Classifier"
        ]
    })

    st.table(dataset_info)

    st.markdown("---")

    st.header("🌱 Supported Crop Categories")

    crops = [
        "Rice",
        "Maize",
        "Chickpea",
        "Kidney Beans",
        "Pigeon Peas",
        "Moth Beans",
        "Mung Bean",
        "Black Gram",
        "Lentil",
        "Pomegranate",
        "Banana",
        "Mango",
        "Grapes",
        "Watermelon",
        "Muskmelon",
        "Apple",
        "Orange",
        "Papaya",
        "Coconut",
        "Cotton",
        "Jute",
        "Coffee"
    ]

    cols = st.columns(4)

    for index, crop_name in enumerate(crops):

        with cols[index % 4]:

            st.write(f"🌱 {crop_name}")

    st.markdown("---")

    st.success(
        "✅ Smart AI Farm Assistant is ready for demonstration!"
    )