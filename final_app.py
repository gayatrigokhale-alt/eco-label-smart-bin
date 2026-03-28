import streamlit as st
import streamlit.components.v1 as components  

# --- APP SETUP & MEMORY ---
if 'total_points' not in st.session_state:
    st.session_state.total_points = 0

def add_points(amount):
    st.session_state.total_points += amount
st.set_page_config(page_title="Eco-Label Smart Bin", layout="wide")

st.title("♻️ Eco-Label Vision: Smart Bin")

#Model
tm_model_url = "https://teachablemachine.withgoogle.com/models/e-YgEfC7F/" 

# This HTML/JS block runs the camera in the browser 
tm_html = f"""
    <div style="text-align: center; font-family: sans-serif;">
        <div id="webcam-container" style="background: #000; width: 400px; height: 400px; margin: 0 auto; border-radius: 10px;"></div>
        <div id="label-container" style="font-size: 24px; font-weight: bold; margin-top: 15px;">Model Status: Ready</div>
        <button id="start-btn" onclick="init()" style="margin-top: 10px; padding: 15px 30px; background: #2e7d32; color: white; border: none; border-radius: 5px; cursor: pointer; font-size: 18px;">
            📸 Click to Start Camera
        </button>
    </div>
    
    <script src="https://cdn.jsdelivr.net/npm/@tensorflow/tfjs@latest/dist/tf.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/@teachablemachine/image@latest/dist/teachablemachine-image.min.js"></script>
    <script type="text/javascript">
        let model, webcam, labelContainer, maxPredictions;

        async function init() {{
            const startBtn = document.getElementById("start-btn");
            startBtn.innerHTML = "⌛ Initializing...";
            startBtn.disabled = true;

            try {{
                const modelURL = "{tm_model_url}" + "model.json";
                const metadataURL = "{tm_model_url}" + "metadata.json";
                
                console.log("Loading model from:", modelURL);
                model = await tmImage.load(modelURL, metadataURL);
                maxPredictions = model.getTotalClasses();

                const flip = true; 
                webcam = new tmImage.Webcam(400, 400, flip);
                
                console.log("Requesting Camera...");
                await webcam.setup(); 
                await webcam.play();
                
                window.requestAnimationFrame(loop);

                document.getElementById("webcam-container").appendChild(webcam.canvas);
                labelContainer = document.getElementById("label-container");
                labelContainer.innerHTML = "Scanning...";
                startBtn.style.display = "none"; // Hide button once started
            }} catch (e) {{
                console.error(e);
                alert("Camera Error: " + e.message);
                startBtn.innerHTML = "❌ Error (Check Console)";
                startBtn.disabled = false;
            }}
        }}

        async function loop() {{
            webcam.update();
            await predict();
            window.requestAnimationFrame(loop);
        }}

        async function predict() {{
            const prediction = await model.predict(webcam.canvas);
            prediction.sort((a, b) => b.probability - a.probability);
            
            // We use double curly braces here because this is inside a Python f-string
            if (prediction[0].probability > 0.60) {{
                labelContainer.innerHTML = "Detected: " + prediction[0].className + " (" + (prediction[0].probability * 100).toFixed(0) + "%)";
            }} else {{
                labelContainer.innerHTML = "Scanning for items...";
            }}
        }}
    </script>
"""

col1, col2 = st.columns([2, 1])

with col1:
    st.write("### 📸 AI Visual Scanner")
    components.html(tm_html, height=600)

with col2:
    st.write("### 📋 Disposal Instructions")
    st.success("✅ **Recyclable**: Plastic (1, 2, 5), Paper, Glass, Metal")
    st.error("🚫 **Non-Recyclable**: Plastic (3, 6, 7), Food-stained Paper")
    
    # Material Confirmation
    type_confirmed = st.selectbox("Confirm Material:", ["Select...", "Plastic", "Metal", "Paper", "Glass"])

    # --- DYNAMIC INSTRUCTIONS OVERLAY ---
    st.markdown("### 💡 Expert Sorting Tips")
    
    if type_confirmed == "Plastic":
        st.info("🧴 **Wash & Dry:** Please rinse out food residue. Leftover liquids contaminate the entire batch!")
        # --- RESIN SELECTOR HERE ---
        resin_code = st.selectbox("Identify Resin Code (Look for the triangle 1-7):", [1, 2, 3, 4, 5, 6, 7])
        if resin_code in [1, 2, 5]:
            st.success(f"✅ Resin {resin_code} ({['','PETE','HDPE','','','PP'][resin_code] if resin_code in [1,2,5] else ''}) is High-Value & Recyclable!")
        else:
            st.warning(f"⚠️ Resin {resin_code} is usually Landfill. Check local bins.")
        # -----------------------------------
    elif type_confirmed == "Metal":
        st.info("🥫 **Remove Labels:** If possible, peel off paper labels. Aluminum cans are 100% recyclable if clean!")
    elif type_confirmed == "Paper":
        st.warning("🍕  If the paper is stained with oil or grease, it CANNOT be recycled. Put it in General Waste.")
    elif type_confirmed == "Glass":
        st.info("🍾 **Cap Off:** Remove metal or plastic caps before disposing of glass bottles.")
    else:
        st.caption("Select a material above to see specific cleaning instructions.")
    # Log Action
    if st.button("Log Correct Disposal"):
        if type_confirmed != "Select...":
            # Track count and points
            if 'items_scanned' not in st.session_state:
                st.session_state.items_scanned = 0
            
            st.session_state.items_scanned += 1
            
            if type_confirmed == "Plastic":
                add_points(10)
                st.success("High-Value Plastic Logged! +10 Points")
            elif type_confirmed == "Metal":
                add_points(15)
                st.success("Infinite-Recycle Metal Logged! +15 Points")
            else:
                add_points(5)
                st.success(f"{type_confirmed} Logged! +5 Points")
            
            st.balloons()
        else:
            st.error("Please select a material first!")

    st.write("### 🏆 Live Impact")
    
    # Dynamic Metric: Shows real count from session state
    scanned_count = st.session_state.get('items_scanned', 0)
    st.metric("Total Items Sorted", scanned_count)

    # --- BADGES ---
    st.write("---")
    st.subheader("🌟 Your Achievements")
    st.metric("Total Eco-Points", st.session_state.total_points)

    if st.session_state.total_points >= 50:
        st.markdown("### 🥇 **MASTER RECYCLER**")
        st.caption("You've saved the equivalent of 1kg of CO2!")
    elif st.session_state.total_points >= 20:
        st.markdown("### 🥈 **ECO-PROTECTOR**")
        st.caption("Keep it up! You're making a difference.")
    else:
        st.markdown("### 🌱 **SEEDLING**")
        st.caption("Scan items to grow your rank!")
    st.write("---")
    st.subheader("🌱 Progress to Master Recycler")
    
    # Calculate progress (0.0 to 1.0) based on a target of 50 points
    target = 50
    current_points = st.session_state.total_points
    progress_percentage = min(current_points / target, 1.0)
    
    # Display the bar
    st.progress(progress_percentage)
    
    # Text helper for the bar
    if current_points < target:
        st.write(f"✨ Just **{target - current_points} more points** to reach Master Recycler!")
    else:
        st.write("🎉 **Goal Reached!** You are a Master Recycler.")