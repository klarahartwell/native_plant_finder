from drafter import *
from dataclasses import dataclass
from bakery import assert_equal

#design elements
set_website_style("sakura")
add_website_css("*", """font-family: Georgia, serif;""")
add_website_css("html, body", "background-color: #eef5e9; min-height: 100%;")
add_website_css("#drafter-body--", "background-color: #eef5e9; min-height: 100vh;")
add_website_css("#drafter-body--", "font-family: Georgia, serif; background-color: #eef5e9;")
change_color(Header("Native Plant Finder"), "darkgreen")
add_website_css(".plant-card", """
    border: 2px solid #2d5a27;
    border-radius: 8px;
    padding: 12px;
    margin: 8px 0;
    background-color: white;""")
add_website_css("h1", """
    color: #2d5a27;
    font-family: Georgia, serif;
    font-size: 40px;""")
add_website_css("h2", """
    color: #2d5a27;
    font-family: Georgia, serif;
    font-size: 28px;""")
add_website_css("p", """
    color: #2d5a27;
    font-family: Georgia, serif;
    font-size: 30px;""")
add_website_css("#drafter-body--", "width: 100%; max-width: none; margin: 0; padding: 20px; box-sizing: border-box; text-align: center;")
add_website_css("img", """
    display: block;
    margin-left: auto;
    margin-right: auto;""")
add_website_css("button", """
    margin: 5px;""")
add_website_css("button", """
    font-size: 20px;
    padding: 14px 24px;
    margin: 8px;
    border-radius: 8px;""")
add_website_css("button", """
    background-color: #367c80;
    color: white;
    font-size: 20px;
    padding: 14px 24px;
    margin: 8px;
    border-radius: 8px;""")
add_website_css("select", """
    font-size: 20px;
    padding: 12px;
    width: 250px;
    height: 50px;""")
add_website_css("input", """
    font-size: 20px;
    padding: 12px;
    width: 250px;
    height: 45px;""")
set_website_framed(False)

#dataclasses
@dataclass
class Plant:
    name: str
    native_regions: list[int]
    sun: str
    mature_size_sqft: float
    difficulty: str
    bloom_months: list[int]
    #image: str

@dataclass
class State:
    location: str
    gardening_level: str
    space_sqft: int
    recommended_plants: list[Plant]
    saved_plants: list[Plant]

#plant data
ALL_PLANTS = [
    Plant("Sweet Pepperbush", [63, 84], "Full sun to full shade", 8, "beginner", [7, 9]),
    Plant("Inkberry Holly", [63, 84], "Full sun to partial shade", 8, "beginner", [5, 6]),
    Plant("Highbush Blueberry", [63, 84], "Full sun to partial shade", 12, "intermediate", [4, 5]),
    Plant("Bayberry", [63, 84], "Full sun to partial shade", 10, "beginner", [4, 5]),
    Plant("Swamp Rose", [63, 84], "Full sun to partial shade", 6, "intermediate", [6, 8]),
    Plant("Swamp Milkweed", [63, 84], "Full sun to partial shade", 5, "beginner", [6, 8]),
    Plant("Seaside Goldenrod", [63, 84], "Full sun", 6, "beginner", [8, 10]),
    Plant("Butterfly Weed", [63, 84, 67], "Full sun", 2, "beginner", [6, 8]),
    Plant("Blue Flag Iris", [63, 84], "Full sun to partial shade", 3, "intermediate", [5, 7]),
    Plant("Switchgrass", [63, 84], "Full sun", 6, "beginner", [7, 10]),
    Plant("Pink Muhly Grass", [63, 84], "Full sun", 3, "beginner", [9, 11]),
    Plant("Little Bluestem", [63, 84], "Full sun", 4, "beginner", [8, 10]),
    Plant("Cinnamon Fern", [63, 84], "Partial shade to full shade", 3, "intermediate", []),
    Plant("Coastal Plain Bushy St. John's Wort", [63, 84], "Full sun to partial shade", 5, "beginner", [7, 9]),
    Plant("Buttonbush", [63, 84], "Full sun to partial shade", 10, "beginner", [6, 8]),
    Plant("Winterberry", [63, 84], "Full sun to partial shade", 10, "beginner", [6, 7]),
    Plant("Black Huckleberry", [63, 84], "Full sun to partial shade", 3, "intermediate", [5, 6]),
    Plant("Coastal Plain Joe-Pye Weed", [63, 84], "Full sun to partial shade", 5, "beginner", [7, 9]),
    Plant("Wild Bergamot", [63, 84], "Full sun to partial shade", 4, "beginner", [6, 8]),
    Plant("Narrow-Leaved Mountain Mint", [63, 84], "Full sun to partial shade", 3, "beginner", [6, 8]),
    Plant("Cardinal Flower", [63, 84], "Full sun to partial shade", 4, "intermediate", [7, 9]),
    Plant("Broomsedge Bluestem", [63, 84], "Full sun", 4, "beginner", [9, 11]),
    Plant("Coastal Panicgrass", [63, 84], "Full sun", 6, "beginner", [8, 10]),
    Plant("Netted Chain Fern", [63, 84], "Partial shade to full shade", 2, "intermediate", []),
    Plant("Northern Spicebush", [64], "Partial shade to full shade", 10, "beginner", [3, 4]),
    Plant("Mapleleaf Viburnum", [64], "Partial shade to full shade", 6, "beginner", [5, 6]),
    Plant("New Jersey Tea", [64], "Full sun to partial shade", 3, "beginner", [5, 7]),
    Plant("Hearts-a-Bustin", [64], "Partial shade to full shade", 10, "intermediate", [5, 6]),
    Plant("White Wood Aster", [64], "Partial shade to full shade", 3, "beginner", [8, 10]),
    Plant("Wild Geranium", [64], "Partial shade to full shade", 2, "beginner", [4, 6]),
    Plant("Virginia Bluebells", [64], "Partial shade to full shade", 2, "intermediate", [3, 5]),
    Plant("Black-Eyed Susan", [64], "Full sun to partial shade", 3, "beginner", [6, 9]),
    Plant("Foamflower", [64], "Partial shade to full shade", 1, "beginner", [4, 5]),
    Plant("Pennsylvania Sedge", [64], "Partial shade to full shade", 1, "beginner", [4, 5]),
    Plant("Bottlebrush Grass", [64], "Partial shade to full shade", 4, "beginner", [6, 8]),
    Plant("Christmas Fern", [64], "Partial shade to full shade", 2, "beginner", []),
    Plant("Maidenhair Fern", [64], "Partial shade to full shade", 2, "intermediate", []),
    Plant("Mountain Laurel", [58], "Partial shade to full shade", 10, "intermediate", [5, 6]),
    Plant("Witch Hazel", [58], "Full sun to partial shade", 15, "beginner", [10, 12]),
    Plant("Lowbush Blueberry", [58], "Full sun to partial shade", 2, "intermediate", [5, 6]),
    Plant("Purple-Flowering Raspberry", [58], "Partial shade to full shade", 6, "beginner", [6, 8]),
    Plant("Wild Columbine", [58], "Partial shade to full shade", 3, "beginner", [4, 6]),
    Plant("Sharp-Lobed Hepatica", [58], "Partial shade to full shade", 1, "advanced", [3, 4]),
    Plant("Red Trillium", [58], "Partial shade to full shade", 1, "intermediate", [4, 5]),
    Plant("Zigzag Goldenrod", [58], "Partial shade to full shade", 3, "beginner", [7, 9]),
    Plant("Marginal Wood Fern", [58], "Partial shade to full shade", 2, "beginner", []),
    Plant("Rock Polypody", [58], "Partial shade to full shade", 1, "intermediate", []),
    Plant("Pennsylvania Sedge", [58], "Partial shade to full shade", 1, "beginner", [4, 5]),
    Plant("Fragrant Sumac", [67], "Full sun to partial shade", 6, "beginner", [3, 4]),
    Plant("American Hazelnut", [67], "Full sun to partial shade", 15, "beginner", [2, 4]),
    Plant("Ninebark", [67], "Full sun to partial shade", 10, "beginner", [5, 7]),
    Plant("Silky Dogwood", [67], "Full sun to partial shade", 12, "beginner", [5, 6]),
    Plant("Butterfly Milkweed", [67], "Full sun", 2, "beginner", [6, 8]),
    Plant("Wild Blue Phlox", [67], "Partial shade to full shade", 2, "beginner", [4, 5]),
    Plant("Smooth Blue Aster", [67], "Full sun to partial shade", 4, "beginner", [8, 10]),
    Plant("Nodding Onion", [67], "Full sun to partial shade", 1, "beginner", [6, 8]),
    Plant("Big Bluestem", [67], "Full sun", 8, "beginner", [8, 10]),
    Plant("Indian Grass", [67], "Full sun", 8, "beginner", [8, 10]),
    Plant("Interrupted Fern", [67], "Partial shade to full shade", 3, "beginner", []),
    Plant("Rhodora", [60, 62], "Full sun to partial shade", 3, "intermediate", [4, 5]),
    Plant("Sheep Laurel", [60, 62], "Partial shade to full shade", 3, "advanced", [5, 7]),
    Plant("Speckled Alder", [60, 62], "Full sun to partial shade", 15, "intermediate", [3, 4]),
    Plant("Winterberry", [60, 62], "Full sun to partial shade", 10, "beginner", [6, 7]),
    Plant("Bunchberry", [60, 62], "Partial shade to full shade", 1, "advanced", [5, 7]),
    Plant("Painted Trillium", [60, 62], "Partial shade to full shade", 1, "advanced", [4, 6]),
    Plant("Goldthread", [60, 62], "Partial shade to full shade", 0.5, "advanced", [4, 6]),
    Plant("Bluebead Lily", [60, 62], "Partial shade to full shade", 2, "intermediate", [5, 6]),
    Plant("Ostrich Fern", [60, 62], "Partial shade to full shade", 5, "beginner", []),
    Plant("Hay-Scented Fern", [60, 62], "Partial shade to full shade", 2.5, "beginner", []),
    Plant("Tussock Sedge", [60, 62], "Full sun to partial shade", 3, "intermediate", [5, 7]),
    Plant("Rosebay Rhododendron", [69, 70], "Partial shade to full shade", 20, "intermediate", [6, 7]),
    Plant("Wild Hydrangea", [69, 70], "Partial shade to full shade", 5, "beginner", [6, 8]),
    Plant("Bush Honeysuckle", [69, 70], "Full sun to partial shade", 4, "beginner", [5, 7]),
    Plant("Bladdernut", [69, 70], "Partial shade to full shade", 15, "intermediate", [4, 5]),
    Plant("Large-Flowered Trillium", [69, 70], "Partial shade to full shade", 1.5, "intermediate", [4, 5]),
    Plant("Blue Cohosh", [69, 70], "Partial shade to full shade", 3, "advanced", [4, 5]),
    Plant("Blue Mistflower", [69, 70], "Full sun to partial shade", 3, "beginner", [7, 9]),
    Plant("Virginia Strawberry", [69, 70], "Full sun to partial shade", 0.7, "beginner", [4, 6]),
    Plant("River Oats", [69, 70], "Partial shade to full shade", 4, "beginner", [7, 9]),
    Plant("New York Fern", [69, 70], "Partial shade to full shade", 3, "beginner", []),
    Plant("Sensitive Fern", [69, 70], "Partial shade to full shade", 3, "beginner", []),
    ]
    
LEVELS = ["beginner", "intermediate", "advanced", "expert"]

MONTH_NAMES = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

#routes
@route
def index(state: State) -> Page:
    """Display the home page and provide navigation to the main sections."""
    return Page(state, [
        Header("Native Plant Finder", 1),
        LineBreak(),
        Paragraph("Find native plants for your garden in DE, NJ, and PA."),
        LineBreak(),
        Button("Get started", location_page),
        Button("What are native plants?", about_page),
        LineBreak(),
        LineBreak(),
        Image("native_plants.jpg", 600, 800)
    ])

@route
def about_page(state: State) -> Page:
    """Display an explanation of native plants and the project's data sources."""
    return Page(state, [
        Header("What are native plants?", 1),
        LineBreak(),
        Paragraph("Native plants are plants that grew in this region before European settlement. "),
        Paragraph("Local insects and birds evolved alongside them, so:"),
        Paragraph("they support more wildlife and usually need less watering than non-native plants."),
        LineBreak(), LineBreak(),
        "Plant data/Sources: ",
        LineBreak(),
        "- bplant.org. \"Ecoregions of North America.\" https://bplant.org/regions.php. Accessed November 2026.",
        LineBreak(),
        "- U.S. Environmental Protection Agency. \"Level III and IV Ecoregions of the Continental United States.\" https://www.epa.gov/eco-research/level-iii-and-iv-ecoregions-continental-united-states. Accessed November 2026.",
        LineBreak(),
        Button("Back to home", index),
    ])

@route
def start_over(state: State) -> Page:
    """Reset the user's garden preferences and saved plants, then return home."""
    state.location = ""
    state.gardening_level = "beginner"
    state.space_sqft = 0
    state.recommended_plants = []
    state.saved_plants = []
    return index(state)

@route
def set_location(state: State, location: str) -> Page:
    """Save the selected ecoregion and go to the gardening preferences page."""
    state.location = location
    return preferences_page(state)

@route
def location_page(state: State) -> Page:
    """Display the ecoregion map and let the user choose a region with a select box."""
    return Page(state, [
        Header("Where is your garden?", 1),
        LineBreak(),
        Paragraph("Find your area on the map, then pick its region number below."),
        LineBreak(),
        Image("ecoregions.png", width=450),
        LineBreak(),
        SelectBox("location", ["58", "60", "62", "63", "64", "67", "69", "70", "84"], state.location),
        Button("Next", set_location),
    ])

@route
def preferences_page(state: State) -> Page:
    """Display the gardening experience levels the user can choose from."""
    return Page(state, [
        Header("What is your gardening level?", 1),
        LineBreak(),
        Header("Beginner: I'm new to gardening and want easy plants.", 2),
        Button("Beginner", pick_beginner),
        LineBreak(),
        Header("Intermediate: I've grown some plants and can handle a bit more care.", 2),
        Button("Intermediate", pick_intermediate),
        LineBreak(),
        Header("Advanced: I'm comfortable with soil, pruning, and seasonal care.", 2),
        Button("Advanced", pick_advanced),
        LineBreak(),
        Header("Expert: I want challenging or specialized plants.", 2),
        Button("Expert", pick_expert),
    ])

@route
def pick_beginner(state: State) -> Page:
    """Set the gardening level to beginner and advance to the space page."""
    state.gardening_level = "beginner"
    return space_page(state)

@route
def pick_intermediate(state: State) -> Page:
    """Set the gardening level to intermediate and advance to the space page."""
    state.gardening_level = "intermediate"
    return space_page(state)

@route
def pick_advanced(state: State) -> Page:
    """Set the gardening level to advanced and advance to the space page."""
    state.gardening_level = "advanced"
    return space_page(state)

@route
def pick_expert(state: State) -> Page:
    """Set the gardening level to expert and advance to the space page."""
    state.gardening_level = "expert"
    return space_page(state)

@route
def set_space(state: State, space: str) -> Page:
    """Make sure the garden area is valid then filter native plants by region, space, and skill level, and display the results."""
    if not space.isdigit():
        return Page(state, [
            Paragraph("Please enter a whole number, like 50."),
            LineBreak(),
            Header("Enter the area in square feet.", 2),
            TextBox("space", ""),
            Button("Next", set_space),
        ])
    if int(space) <= 0:
        return Page(state, [
            Paragraph("Your space needs to be greater than 0."),
            LineBreak(),
            Header("Enter the area in square feet.", 2),
            TextBox("space", ""),
            Button("Next", set_space),
        ])
    state.space_sqft = int(space)
    state.recommended_plants = []
    region = int(state.location)
    for plant in ALL_PLANTS:
        if (region in plant.native_regions
                and plant.mature_size_sqft <= state.space_sqft
                and LEVELS.index(plant.difficulty) <= LEVELS.index(state.gardening_level)):
            state.recommended_plants.append(plant)
    return results_page(state)

@route
def space_page(state: State) -> Page:
    """Display the garden area input and an image to help estimate available space."""
    return Page(state, [
        Header("How much garden space do you have?", 1),
        LineBreak(),
        Header("Enter the area in square feet (for example, 50). A visual is below to help you estimate how much space you have.", 2),
        LineBreak(),
        Image("sq_ft_visual.png", width=450),
        LineBreak(),
        TextBox("space", ""),
        Button("Next", set_space),
    ])

@route
def results_page(state: State) -> Page:
    """Display matching plants and let the user save a plant to the garden plan."""
    content = [Header("Plants for you -- Name | Sun | Mature Size | Bloom Months:", 1), LineBreak(), LineBreak()]
    if len(state.recommended_plants) == 0:
        content.append(Paragraph("No matches. Try a larger space or a different region."))
    else:
        for plant in state.recommended_plants:
            #content.append(plant.name + " | " + plant.sun + " | " + str(plant.mature_size_sqft) + " sq ft" + " | ")
            if len(plant.bloom_months) == 2:
                bloom = "Blooms: " + MONTH_NAMES[plant.bloom_months[0] - 1] + " to " + MONTH_NAMES[plant.bloom_months[1] - 1]
            else:
                bloom = "Foliage only"
            content.append(Div(
                change_text_size(bold(plant.name), "20px"), LineBreak(),
                "Sun: " + plant.sun, LineBreak(),
                "Mature size: " + str(plant.mature_size_sqft) + " sq ft", LineBreak(),
                bloom,
                classes="plant-card"))
        #a list comprehension builds a list of plant names for the dropdown
        content.append(Header("Pick a plant to save:", 2))
        content.append(SelectBox("plant_name",
                                 [p.name for p in state.recommended_plants],
                                 state.recommended_plants[0].name))
        content.append(Button("Save plant", save_plant))
        content.append(LineBreak())
        content.append(Header("Saved so far: " + str(len(state.saved_plants)), 2))
        content.append(Button("View my garden plan", plan_page))
    content.append(LineBreak())
    content.append(Button("Start over", start_over))
    return Page(state, content)

@route
def save_plant(state: State, plant_name: str) -> Page:
    """Add the selected recommended plant to the saved list if it is not already there."""
    for plant in state.recommended_plants:
        if plant.name == plant_name:
            already_saved = False
            for saved in state.saved_plants:
                if saved.name == plant_name:
                    already_saved = True
            if not already_saved:
                state.saved_plants.append(plant)
    return results_page(state)

@route
def plan_page(state: State) -> Page:
    """Display saved plants, total space, and the months covered by their blooms."""
    content = [Header("My Garden Plan:", 1), LineBreak(), Header("We check March through November, when most pollinators are active.", 2), LineBreak(), LineBreak()]
    if len(state.saved_plants) == 0:
        content.append(Header("You haven't saved any plants yet.", 2))
    else:
        months_covered = []
        total_space = 0
        for plant in state.saved_plants:
            total_space += plant.mature_size_sqft
            if len(plant.bloom_months) == 2:
                content.append(Header(plant.name + " blooms "
                               + MONTH_NAMES[plant.bloom_months[0] - 1] + " to "
                               + MONTH_NAMES[plant.bloom_months[1] - 1], 2))
                for month in range(plant.bloom_months[0], plant.bloom_months[1] + 1):
                    if month not in months_covered:
                        months_covered.append(month)
            else:
                content.append(Header(plant.name + " (foliage only)", 2))
            content.append(LineBreak())

        content.append(Header("Space used: " + str(total_space) + " of " + str(state.space_sqft) + " sq ft", 2))
        if total_space > state.space_sqft:
            content.append(Header("Your plan is bigger than your garden. Consider removing a plant.", 2))
        content.append(LineBreak())
        missing = []
        for month in range(3, 12):
            if month not in months_covered:
                missing.append(MONTH_NAMES[month - 1])
        if len(missing) == 0:
            content.append(Header("Something in your garden blooms every month from March to November.", 2))
        else:
            content.append(Header("No blooms in: " + ", ".join(missing), 2))
        content.append(LineBreak())
        content.append(Header("Pick a plant to remove:", 2))
        content.append(SelectBox("plant_name",
                                 [p.name for p in state.saved_plants],
                                 state.saved_plants[0].name))
        content.append(Button("Remove plant", remove_plant))
    content.append(LineBreak())
    content.append(Button("Back to results", results_page))
    content.append(Button("Start over", start_over))
    return Page(state, content)

@route
def remove_plant(state: State, plant_name: str) -> Page:
    """Remove the selected plant from the saved garden plan and refresh the plan page."""
    kept = []
    for plant in state.saved_plants:
        if plant.name != plant_name:
            kept.append(plant)
    state.saved_plants = kept
    return plan_page(state)

set_website_title("Native Plant Finder")
set_site_information(
    author="Klara Hartwell",
    description="Find native plants for your garden based on your region, gardening level, and space.",
    sources="Plant data: bplant.org, \"Ecoregions of North America.\" Map: U.S. EPA, \"Level III and IV Ecoregions of the Continental United States.\"",
    planning=["brainstorm.pdf", "design.pdf"],
    links=["https://github.com/klarahartwell/native_plant_finder"]
)
hide_debug_information()
set_website_framed(False)

#unit tests, tested using functions to make sure that all of the routes are tested

def test_index_route():
    """Test that the home route does not change the state."""
    state = State("", "beginner", 0, [], [])
    index(state)
    assert_equal(state, State("", "beginner", 0, [], []))

def test_about_page_route():
    """Test that the information route does not change the state."""
    state = State("", "beginner", 0, [], [])
    about_page(state)
    assert_equal(state, State("", "beginner", 0, [], []))

def test_start_over_route():
    """Test that starting over resets all garden choices."""
    plant = Plant("Test Plant", [63], "Full sun", 2, "beginner", [6, 7])
    state = State("63", "advanced", 20, [plant], [plant])
    start_over(state)
    assert_equal(state.location, "")
    assert_equal(state.gardening_level, "beginner")
    assert_equal(state.space_sqft, 0)
    assert_equal(state.recommended_plants, [])
    assert_equal(state.saved_plants, [])

def test_set_location_route():
    """Test that choosing a location updates the state."""
    state = State("", "beginner", 0, [], [])
    set_location(state, "63")
    assert_equal(state.location, "63")

def test_location_page_route():
    """Test that the location page does not change the state."""
    state = State("", "beginner", 0, [], [])
    location_page(state)
    assert_equal(state.location, "")

def test_preferences_page_route():
    """Test that the preferences page does not change the state."""
    state = State("63", "beginner", 0, [], [])
    preferences_page(state)
    assert_equal(state.gardening_level, "beginner")

def test_pick_beginner_route():
    """Test that selecting beginner updates the gardening level."""
    state = State("63", "expert", 0, [], [])
    pick_beginner(state)
    assert_equal(state.gardening_level, "beginner")

def test_pick_intermediate_route():
    """Test that selecting intermediate updates the gardening level."""
    state = State("63", "beginner", 0, [], [])
    pick_intermediate(state)
    assert_equal(state.gardening_level, "intermediate")

def test_pick_advanced_route():
    """Test that selecting advanced updates the gardening level."""
    state = State("63", "beginner", 0, [], [])
    pick_advanced(state)
    assert_equal(state.gardening_level, "advanced")

def test_pick_expert_route():
    """Test that selecting expert updates the gardening level."""
    state = State("63", "beginner", 0, [], [])
    pick_expert(state)
    assert_equal(state.gardening_level, "expert")

def test_set_space_route_filters_plants():
    """Test that plant recommendations match the user's preferences."""
    state = State("63", "beginner", 0, [], [])
    set_space(state, "8")
    recommended_names = [plant.name for plant in state.recommended_plants]
    assert_equal("Switchgrass" in recommended_names, True)
    assert_equal("Highbush Blueberry" in recommended_names, False)
    assert_equal(all(plant.mature_size_sqft <= 8 for plant in state.recommended_plants), True)
    assert_equal(all(plant.difficulty == "beginner" for plant in state.recommended_plants), True)

def test_set_space_rejects_non_number():
    """Test that non-numeric garden areas are rejected."""
    state = State("63", "beginner", 0, [], [])
    set_space(state, "abc")
    assert_equal(state.space_sqft, 0)
    assert_equal(state.recommended_plants, [])

def test_set_space_rejects_zero():
    """Test that a garden area of zero is rejected."""
    state = State("63", "beginner", 0, [], [])
    set_space(state, "0")
    assert_equal(state.space_sqft, 0)
    assert_equal(state.recommended_plants, [])

def test_space_page_route():
    """Test that the space page does not change the state."""
    state = State("63", "beginner", 0, [], [])
    space_page(state)
    assert_equal(state.space_sqft, 0)

def test_results_page_route():
    """Test that the results page works when there are no matches."""
    state = State("63", "beginner", 10, [], [])
    results_page(state)
    assert_equal(state.recommended_plants, [])

def test_results_page_with_recommendations():
    """Test that the results page works when plants are recommended."""
    plant = Plant("Test Plant", [63], "Full sun", 2, "beginner", [6, 7])
    state = State("63", "beginner", 10, [plant], [])
    results_page(state)
    assert_equal(state.recommended_plants, [plant])

def test_save_plant_route():
    """Test that saving a recommended plant adds it to the saved list."""
    plant = Plant("Test Plant", [63], "Full sun", 2, "beginner", [6, 7])
    state = State("63", "beginner", 10, [plant], [])
    save_plant(state, "Test Plant")
    assert_equal(state.saved_plants, [plant])

def test_save_plant_does_not_add_duplicates():
    """Test that saving the same plant twice only saves it once."""
    plant = Plant("Test Plant", [63], "Full sun", 2, "beginner", [6, 7])
    state = State("63", "beginner", 10, [plant], [])
    save_plant(state, "Test Plant")
    save_plant(state, "Test Plant")
    assert_equal(len(state.saved_plants), 1)

def test_save_plant_ignores_unknown_name():
    """Test that a plant not in the recommendations cannot be saved."""
    plant = Plant("Test Plant", [63], "Full sun", 2, "beginner", [6, 7])
    state = State("63", "beginner", 10, [plant], [])
    save_plant(state, "Different Plant")
    assert_equal(state.saved_plants, [])

def test_plan_page_route():
    """Test that the garden plan works with no saved plants."""
    state = State("63", "beginner", 10, [], [])
    plan_page(state)
    assert_equal(state.saved_plants, [])

def test_plan_page_with_saved_plants():
    """Test that the garden plan works with saved plants."""
    plant = Plant("Test Plant", [63], "Full sun", 2, "beginner", [6, 7])
    state = State("63", "beginner", 10, [], [plant])
    plan_page(state)
    assert_equal(state.saved_plants, [plant])

def test_remove_plant_route():
    """Test that removing a plant keeps the other saved plants."""
    first = Plant("First Plant", [63], "Full sun", 2, "beginner", [6, 7])
    second = Plant("Second Plant", [63], "Partial shade", 3, "beginner", [7, 8])
    state = State("63", "beginner", 10, [], [first, second])
    remove_plant(state, "First Plant")
    assert_equal(state.saved_plants, [second])

def run_tests():
    """Run all unit tests for the project."""
    test_index_route()
    test_about_page_route()
    test_start_over_route()
    test_set_location_route()
    test_location_page_route()
    test_preferences_page_route()
    test_pick_beginner_route()
    test_pick_intermediate_route()
    test_pick_advanced_route()
    test_pick_expert_route()
    test_set_space_route_filters_plants()
    test_set_space_rejects_non_number()
    test_set_space_rejects_zero()
    test_space_page_route()
    test_results_page_route()
    test_results_page_with_recommendations()
    test_save_plant_route()
    test_save_plant_does_not_add_duplicates()
    test_save_plant_ignores_unknown_name()
    test_plan_page_route()
    test_plan_page_with_saved_plants()
    test_remove_plant_route()

run_tests()

start_server(State("", "beginner", 0, [], []), framed=False)
