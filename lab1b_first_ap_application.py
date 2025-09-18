import streamlit as st
import ollama
import chromadb

documents = [
    "A major challenge facing many states in the United States today is the inefficiency and inaccessibility of public transportation, alongside aging and overburdened road systems. While urban centers often have multiple transit options, working-class communities in less densely populated areas frequently face significant transportation barriers. This issue is not just an inconvenience—it has social, economic, and environmental repercussions. One promising solution lies in leveraging artificial intelligence (AI) to analyze, optimize, and improve both road infrastructure and public transportation networks, ensuring equitable access and efficiency for all citizens.",

    "Taking Indiana as a case study highlights the extent of the problem. While Indiana does have public transportation options, their coverage and frequency are limited, particularly outside larger metropolitan areas such as Indianapolis. Many residents in smaller towns or rural regions are effectively forced to rely on personal vehicles, which increases transportation costs, limits mobility for those without access to a car, and contributes heavily to carbon emissions. For working-class individuals who may not have flexible schedules or disposable income for frequent car use, these limitations can prevent them from accessing jobs, education, and essential services. Public transportation that is sparse, infrequent, or poorly connected compounds these inequalities, creating pockets of transit deserts across the state.",

    "Beyond accessibility, road systems themselves are often inefficiently managed. Congestion, poor maintenance, and a lack of adaptive planning contribute to delays and unsafe conditions. In many areas, transportation planners must make decisions based on incomplete data or outdated traffic models. This is where AI can make a substantial difference. By collecting and analyzing real-time data from vehicles, sensors, traffic cameras, and mobile devices, AI systems can identify patterns in road usage, congestion hotspots, and accident-prone areas. Predictive models can then be developed to recommend improvements, whether through road redesigns, additional lanes, smarter traffic signaling, or alternative transit options.",

    "AI can also play a pivotal role in designing better public transportation networks. Machine learning models can analyze population density, commuter patterns, and historical transit usage to determine where bus or train routes are most needed. Dynamic scheduling, powered by AI, could allow buses and trains to operate more frequently in high-demand areas while reducing service in areas with consistently low usage, thereby improving efficiency and reducing operating costs. For Indiana, this could mean more frequent service connecting suburban and rural areas to major employment hubs, enabling more working-class residents to access stable jobs without relying solely on private vehicles.",

    "Furthermore, AI-driven simulations can test the potential impact of infrastructure changes before implementation. For example, transportation planners could model the effects of a new bus route, expanded bike lanes, or redesigned intersections. By simulating traffic patterns under different scenarios, they can identify the most effective interventions without the cost and disruption of trial-and-error construction. AI can also support long-term planning by forecasting population growth and urban expansion, ensuring that new developments integrate seamlessly into transportation systems and that future residents have reliable options for moving around.",

    "Environmental benefits are another crucial consideration. The reliance on personal vehicles contributes significantly to greenhouse gas emissions, worsening climate change and air quality. By optimizing public transportation and road systems, AI can help reduce the number of single-occupancy vehicles on the road. Improved transit accessibility encourages people to leave their cars at home, which decreases emissions and promotes sustainability. Additionally, AI can help cities monitor and reduce traffic congestion, further minimizing unnecessary idling and fuel consumption. In this way, AI-driven transportation improvements are not only socially equitable but environmentally responsible.",

    "Another advantage of using AI in transportation is cost efficiency. Traditional methods of traffic and transit analysis often require extensive manpower, manual surveys, and periodic assessments. AI can automate much of this work, processing vast amounts of data continuously and identifying actionable insights. This enables local and state governments to allocate resources more effectively, focusing on areas that will yield the most significant improvements for residents. For working-class communities, this could mean faster travel times, safer roads, and more reliable transit, without the need for prohibitive investments in infrastructure that may not yield maximum benefit.",

    "Equity considerations are particularly important. AI systems can highlight underserved areas where residents face mobility challenges, guiding investments to neighborhoods that are often overlooked in traditional planning. For example, AI could reveal that a particular township in Indiana has very few public transit options despite a high number of commuting workers. This insight could lead to targeted improvements, such as new bus routes or ride-share partnerships, directly addressing inequality in transportation access. By focusing on data-driven solutions, planners can ensure that improvements benefit all segments of society, rather than disproportionately favoring already well-served areas.",

    "Implementing AI in transportation also opens opportunities for integration with emerging technologies. Autonomous vehicles, smart traffic lights, and connected infrastructure can all interact with AI systems to create more adaptive and responsive transit networks. For instance, AI could dynamically adjust traffic signals to reduce congestion during peak hours or reroute buses in real time based on passenger demand and traffic conditions. This level of responsiveness is impossible to achieve with traditional planning methods and could significantly improve both efficiency and commuter satisfaction.",

    "However, there are challenges to implementing AI-driven solutions in public transportation and road systems. Data privacy, cost of technology deployment, and resistance to change can all slow adoption. Additionally, AI systems are only as good as the data they receive; incomplete, biased, or inaccurate data can lead to suboptimal recommendations. To mitigate these issues, governments and agencies must ensure proper data collection, maintain transparency in decision-making, and invest in training personnel to interpret and act on AI insights effectively.",

    "In conclusion, improving road systems and public transportation through AI offers transformative potential, especially for working-class individuals who rely heavily on mobility to access employment and services. Using Indiana as an example, the current system’s limitations—including sparse transit coverage, overreliance on cars, and inefficient road planning—create significant social and environmental challenges. AI can analyze real-time data, optimize transit routes, predict traffic patterns, and guide targeted infrastructure investments, all while reducing environmental impact. By combining advanced technology with thoughtful urban planning, states can build transportation systems that are accessible, efficient, equitable, and sustainable. For working-class communities, this means greater access to jobs, reduced commuting costs, and a more livable environment, while for society as a whole, it represents a significant step toward reducing carbon emissions and creating smarter, data-driven urban infrastructure.",

    "Public transportation systems in the United States carry over 10 billion trips per year, yet coverage gaps leave many rural communities underserved, making car ownership almost mandatory for commuting in these areas.",

    "Cities that invest in dedicated bus lanes and high-frequency transit routes experience significantly reduced travel times, with some studies showing average commute reductions of 15–20 percent for public transit users.",

    "Smart traffic signal systems, powered by AI, have been shown to reduce congestion by dynamically adjusting light timings based on real-time traffic, which can lower overall vehicle emissions by up to 12 percent in urban centers.",

    "Electric buses are becoming increasingly common in public fleets, reducing local air pollution and greenhouse gas emissions, while also lowering operating costs due to decreased fuel consumption and maintenance needs.",

    "Bike-sharing programs in cities like Minneapolis and Portland demonstrate that integrating alternative transport modes with public transit can increase overall mobility and reduce short-distance car trips, benefiting both traffic flow and the environment.",

    "Public transportation in New York City carries over 5 million riders daily, highlighting the importance of maintaining and upgrading transit infrastructure to accommodate growing demand.",

    "Bus rapid transit (BRT) systems have been implemented in cities like Los Angeles to improve commute times and reduce congestion by giving buses priority lanes and traffic signal preference.",

    "Studies show that cities with integrated multimodal transit networks experience higher ridership, as commuters can easily switch between buses, trains, and bicycles.",

    "AI-powered traffic management systems can analyze real-time vehicle flows to optimize traffic light timing, reducing congestion and lowering vehicle emissions in urban areas.",

    "Investing in electric buses reduces dependence on fossil fuels and decreases air pollution, contributing to healthier urban environments and more sustainable transit solutions.",

    "Rural communities often face a lack of public transportation, forcing residents to rely on cars, which increases transportation costs and limits access to employment opportunities.",

    "Highway congestion in metropolitan areas costs billions annually in lost productivity, making intelligent traffic management a priority for local governments.",

    "Shared mobility services like ridesharing and microtransit can complement traditional public transit, offering flexible options for commuters in areas with lower transit density.",

    "Commuter rail systems connect suburban areas to city centers, reducing road congestion while providing reliable, high-capacity transit options.",

    "Investing in pedestrian-friendly infrastructure, such as sidewalks and crosswalks, increases safety and encourages more people to walk short distances instead of driving.",

    "AI algorithms can predict traffic bottlenecks before they occur, enabling cities to reroute vehicles and prevent congestion-related delays.",

    "Urban planners use data analytics to identify transit deserts, helping prioritize new routes or service expansions to underserved neighborhoods.",

    "Electric scooters and bike-share programs in urban centers reduce single-occupancy car trips and provide last-mile connectivity to public transit hubs.",

    "Traffic accidents often occur at intersections with poor visibility or signal timing, which can be improved using AI-driven traffic analysis and adaptive signal control.",

    "Investing in light rail systems can reduce vehicle traffic on congested roadways, providing efficient alternatives for commuters traveling to city centers.",

    "AI can help forecast transit demand during special events or peak hours, allowing transit agencies to allocate resources effectively and avoid overcrowding.",

    "Road maintenance delays increase vehicle wear and fuel consumption, highlighting the need for predictive analytics to schedule timely repairs and resurfacing.",

    "Urban congestion contributes significantly to carbon emissions, and expanding public transit options can lower the environmental footprint of daily commutes.",

    "Electric vehicle (EV) charging stations integrated with public transit hubs encourage commuters to adopt cleaner transportation options.",

    "AI-based parking management systems can reduce traffic caused by drivers searching for parking, improving overall road efficiency and lowering emissions.",

    "Accessibility improvements, such as wheelchair ramps and audible announcements, ensure public transportation serves all members of the community equitably.",

    "Data-driven urban planning allows cities to identify neighborhoods most in need of transit infrastructure investments, promoting social equity.",

    "Dedicated bike lanes reduce accidents involving cyclists and promote environmentally friendly commuting alternatives.",

    "Integrating AI with traffic cameras can detect accidents or stalled vehicles in real time, helping emergency responders reach the scene faster and minimize congestion.",

    "Public-private partnerships can fund transit infrastructure improvements, enabling cities to expand service without overburdening public budgets.",

    "Rail freight systems reduce the number of heavy trucks on highways, lowering road wear and greenhouse gas emissions.",

    "Commuters in cities with high-quality public transit report lower stress levels and increased productivity compared to those reliant on cars.",

    "Traffic simulation software helps city planners test road redesigns and predict their impact on congestion before actual construction.",

    "Expanding bus networks in suburban areas increases mobility for residents who lack personal vehicles, improving access to jobs and education.",

    "Smart ticketing systems and mobile payment apps streamline fare collection, reducing boarding times and improving transit efficiency.",

    "Dynamic pricing for toll roads, guided by AI, can help manage congestion by encouraging off-peak travel.",

    "Green infrastructure, such as permeable pavements and urban greenery, can be integrated with road systems to reduce environmental impact.",

    "AI can assist in predicting the lifespan of roads and bridges, allowing governments to budget for preventive maintenance rather than costly emergency repairs.",

    "Transit-oriented development encourages building housing and commercial spaces near public transit stations, reducing car dependency.",

    "AI-enabled autonomous shuttles are being tested in some cities to provide flexible, on-demand public transportation for short trips.",

    "High-frequency bus routes increase reliability and attract more riders, reducing the number of cars on congested roads.",

    "Public transportation reduces traffic fatalities per capita compared to car-dependent commuting, improving overall community safety.",

    "Analysis of commuter patterns using AI can identify underutilized routes, allowing transit agencies to optimize schedules and reduce waste.",

    "Expanded rail networks can connect multiple cities within a region, offering faster, greener alternatives to short-haul flights or highway travel.",

    "Roadway sensors can monitor traffic flow, temperature, and wear, feeding AI models that recommend timely repairs and maintenance schedules.",

    "Access to reliable public transportation is linked to higher employment rates in economically disadvantaged areas.",

    "Bus priority lanes can cut commute times by up to 30% in congested urban corridors, making public transit more competitive with private vehicles.",

    "Implementing adaptive traffic signals improves intersection efficiency and reduces overall vehicle emissions in busy cities.",

    "Micromobility options, like e-bikes and scooters, complement public transit by providing convenient short-distance travel solutions.",

    "Transit agencies can use AI to predict rider demand and deploy additional vehicles during peak periods, reducing overcrowding.",

    "Road pricing schemes guided by AI can encourage off-peak travel and reduce congestion in city centers.",

    "Investment in electric and hybrid buses lowers operating costs while contributing to cleaner air in densely populated areas.",

    "Data from GPS and mobile apps can help cities understand traffic patterns and optimize road network planning.",

    "Integrating public transit with ride-sharing and bike-share programs creates seamless multimodal travel experiences.",

    "Studies show that improving public transit accessibility in suburban areas increases ridership and reduces vehicle miles traveled.",

    "AI can detect unusual traffic patterns caused by accidents or road closures, alerting drivers and rerouting vehicles efficiently.",

    "Urban transit hubs with integrated ticketing, parking, and bicycle facilities promote the use of public transportation.",

    "Optimized route planning using AI can reduce fuel consumption and emissions for bus fleets, improving sustainability.",

    "Government incentives for electric vehicle adoption, combined with AI-managed traffic systems, can reduce urban pollution and congestion."

]

# Initialize Chromadb and create the collection
client = chromadb.PersistentClient(path="./mydb/")
collection = client.get_or_create_collection(name="docs")
    

# Precompute document embeddings and add to the collection
for i, doc in enumerate(documents):
    response = ollama.embed(model="nomic-embed-text", input=doc)
    embeddings = response["embeddings"]
    collection.add(
        ids=[str(i)],
        embeddings=embeddings,
        documents=[doc]
    )

# Function to handle context retrieval and response generation
def get_relevant_context(prompt):
    # Generate embedding for the user's prompt
    prompt_response = ollama.embed(model="nomic-embed-text", input=prompt)
    prompt_embedding = prompt_response["embeddings"]
    results = collection.query(
        query_embeddings=prompt_embedding,
        n_results=1
    )
    relevant_document = results['documents'][0][0] if results and 'documents' in results else None
    return relevant_document

# Streamlit UI
st.title("My First Chatbot App")
user_prompt = st.text_area("Enter a prompt to retrieve context:", height=200)

if st.button("Retrieve Context"):
    context = get_relevant_context(user_prompt)
    if context:
        st.subheader("Relevant Context:")
        st.write(context)
        st.subheader("Generated Response:")
        response = ollama.generate(
            model="llama2",
            prompt=f"Using this data: {context}. Respond to this prompt: {user_prompt}\n"
                  f"{user_prompt}")
        st.write(response.get('response', 'No response generated'))
    else:
        st.write("No relevant context found.")