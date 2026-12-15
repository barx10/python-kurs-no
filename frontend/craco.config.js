const path = require('path');
const {PyodidePlugin} = require("@pyodide/webpack-plugin");

// Store filer (Pyodide og Python-kjernen) holdes utenfor forhåndslagringen.
// Tjenestearbeideren lagrer dem i stedet første gang de brukes (se src/service-worker.js).
const largeFilesNotPrecached = [/\.wasm$/, /\.load_by_url$/];

module.exports = {
  webpack: {
    plugins: {
      add: [
        new PyodidePlugin(),
      ]
    },
    configure: (webpackConfig, {env, paths}) => {
      // Output to ./course (instead of ./build)
      paths.appBuild = webpackConfig.output.path = path.resolve('course');

      // Pyodide-pakken peker til et kildekart som ikke finnes. Ikke prøv å lese det.
      for (const rule of webpackConfig.module.rules) {
        if (rule.loader && rule.loader.includes('source-map-loader')) {
          rule.exclude = [].concat(rule.exclude || [], /node_modules[\\/]pyodide/);
        }
      }

      for (const plugin of webpackConfig.plugins) {
        if (plugin.constructor.name === 'InjectManifest') {
          plugin.config.exclude = [...(plugin.config.exclude || []), ...largeFilesNotPrecached];
        }
      }
      return webpackConfig;
    },
  },
};
