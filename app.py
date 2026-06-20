import gradio as gr

CONVERSION_FACTORS = {
    "Mass": {
        "g": 1.0,
        "kg": 1000.0,
        "mg": 0.001,
        "lb": 453.59237,
        "oz": 28.349523125,
    },
    "Length": {
        "m": 1.0,
        "cm": 0.01,
        "mm": 0.001,
        "km": 1000.0,
        "ft": 0.3048,
        "in": 0.0254,
        "yd": 0.9144,
    },
    "Temperature": {
        "C": None,
        "F": None,
        "K": None,
    },
}


def convert_temperature(value, from_u, to_u):
    if from_u == to_u:
        return value
    if from_u == "C":
        c = value
    elif from_u == "F":
        c = (value - 32) * 5 / 9
    elif from_u == "K":
        c = value - 273.15
    else:
        raise ValueError("Unknown unit")

    if to_u == "C":
        return c
    elif to_u == "F":
        return c * 9 / 5 + 32
    elif to_u == "K":
        return c + 273.15
    else:
        raise ValueError("Unknown unit")


def convert_multiplicative(value, category, from_u, to_u):
    factors = CONVERSION_FACTORS[category]
    base_value = value * factors[from_u]
    result = base_value / factors[to_u]
    return result


def convert(value, category, from_u, to_u):
    if category == "Temperature":
        result = convert_temperature(value, from_u, to_u)
        explanation = f"{value} {from_u} to {result:.4g} {to_u} (Temperature conversion)"
        return result, explanation
    else:
        result = convert_multiplicative(value, category, from_u, to_u)
        explanation = f"{value} {from_u} = {result:.4g} {to_u} (via base unit)"
        return result, explanation


def update_units(category):
    units = list(CONVERSION_FACTORS[category].keys())
    return gr.update(choices=units, value=units[0]), gr.update(choices=units, value=units[1] if len(units) > 1 else units[0])


def ui_convert(value, category, from_unit, to_unit):
    try:
        value = float(value)
    except:
        return "Please enter a valid number.", ""

    try:
        result, explanation = convert(value, category, from_unit, to_unit)
        return f"{value} {from_unit} = {result:.4g} {to_unit}", explanation
    except Exception as e:
        return f"Error: {e}", ""


with gr.Blocks() as demo:
    gr.Markdown(
        """
        ## Universal Unit Converter
        Convert Mass, Length, or Temperature units easily.
        Select the category, enter a value, and click Convert.
        ---
        """
    )

    with gr.Row():
        value = gr.Number(label="Enter Value", value=1.0)
        category = gr.Dropdown(
            label="Select Category",
            choices=list(CONVERSION_FACTORS.keys()),
            value="Mass",
            interactive=True,
        )

    with gr.Row():
        from_unit = gr.Dropdown(
            label="From Unit",
            choices=list(CONVERSION_FACTORS["Mass"].keys()),
            value="kg",
            interactive=True,
        )
        to_unit = gr.Dropdown(
            label="To Unit",
            choices=list(CONVERSION_FACTORS["Mass"].keys()),
            value="g",
            interactive=True,
        )

    convert_btn = gr.Button("Convert")
    result = gr.Textbox(label="Result", interactive=False)
    explanation = gr.Textbox(label="Explanation", interactive=False)

    category.change(fn=update_units, inputs=category, outputs=[from_unit, to_unit])

    convert_btn.click(
        fn=ui_convert,
        inputs=[value, category, from_unit, to_unit],
        outputs=[result, explanation],
    )

if __name__ == "__main__":
    demo.launch()
