import asyncio
import json

from choreographer import Browser
import plotly.graph_objects as go


def test_figurewidget_resizes_with_its_container():
    fig = go.FigureWidget(data=[go.Scatter(y=[1, 2])], layout_template="none")
    state = fig.get_state(
        key=[
            "_widget_data",
            "_widget_layout",
            "_config",
            "_last_layout_edit_id",
            "_last_trace_edit_id",
        ]
    )
    script = """
    async (moduleSource, state) => {
      const url = URL.createObjectURL(new Blob([moduleSource], { type: 'text/javascript' }));
      const { default: createWidget } = await import(url);
      URL.revokeObjectURL(url);
      const container = document.body.appendChild(document.createElement('div'));
      container.style.cssText = 'width: 420px; height: 310px';
      const chart = container.appendChild(document.createElement('div'));
      chart.style.cssText = 'width: 100%; height: 100%';
      const widget = createWidget();
      const events = new EventTarget();
      const writes = [];
      widget.initialize({ model: {
        get(key) { return state[key]; },
        set(key, value) { writes.push(key); state[key] = value; },
        on(event, callback) { events.addEventListener(event, callback); },
        save_changes() {}
      } });
      const rendered = new Promise(resolve =>
        document.addEventListener('plotlywidget-after-render', resolve, { once: true }));
      const remove = widget.render({ el: chart });
      await rendered;

      function setContainerSize(width, height) {
        container.style.width = width + 'px';
        container.style.height = height + 'px';
      }
      function send(key, value) {
        state[key] = value;
        events.dispatchEvent(new Event('change:' + key));
      }
      async function svgSize(width, height) {
        const deadline = performance.now() + 1500;
        while (true) {
          await new Promise(requestAnimationFrame);
          const svg = chart.querySelector('svg.main-svg');
          const w = Number(svg.getAttribute('width')), h = Number(svg.getAttribute('height'));
          if ((w === width && h === height) ||
              performance.now() >= deadline) return [w, h];
        }
      }
      const initial = await svgSize(420, 310);
      writes.length = 0;
      setContainerSize(315, 255);
      const narrow = await svgSize(315, 255);
      const resizeWrites = writes.slice();
      const undos = chart.undoQueue?.index ?? 0;
      send('_py2js_update', {
        style_data: {}, style_traces: [], layout_data: {height: 230},
        trace_edit_id: 1, layout_edit_id: 1
      });
      setContainerSize(480, 355);
      const fixedHeight = await svgSize(480, 230);
      send('_py2js_relayout', {relayout_data: {height: null}, layout_edit_id: 2});
      const clearedHeight = await svgSize(480, 355);
      remove();
      return [initial, narrow, resizeWrites, undos, fixedHeight, clearedHeight];
    }
    """

    async def run():
        async with Browser() as browser:
            tab = await browser.create_tab()
            response = await tab.send_command(
                "Runtime.evaluate",
                {
                    "expression": f"({script})(...{json.dumps([fig._esm, state])})",
                    "awaitPromise": True,
                    "returnByValue": True,
                },
            )
            result = response["result"]
            assert "exceptionDetails" not in result, result.get("exceptionDetails")
            return result["result"]["value"]

    assert asyncio.run(run()) == [[420, 310], [315, 255], [], 0, [480, 230], [480, 355]]
