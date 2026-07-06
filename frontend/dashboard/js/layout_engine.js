class DashboardLayoutEngine {
    constructor() {
        this.layoutContainer = document.getElementById("dynamic-layout");
    }

    switchLayout(layoutDef) {
        if (!layoutDef || !layoutDef.layout_type) {
            this.layoutContainer.className = "layout-default";
            return;
        }

        console.log("Switching layout to:", layoutDef.layout_type);

        // e.g., 'WeatherLayout' -> 'layout-weather'
        const layoutClass = "layout-" + layoutDef.layout_type.toLowerCase().replace("layout", "");
        this.layoutContainer.className = layoutClass;
    }
}
const Layouts = new DashboardLayoutEngine();
