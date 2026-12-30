(function (Scratch) {
    'use strict';

    class aysWindow {
        getInfo() {
            return {
                id: 'window',
                name: 'Python',
                blocks: [
                    {
                        opcode: 'isWindowAvailable',
                        blockType: Scratch.BlockType.BOOLEAN,
                        text: 'aysWindow available?'
                    },
                    {
                        opcode: 'runPython',
                        blockType: Scratch.BlockType.REPORTER,
                        text: 'run Python [PYCODE]',
                        arguments: {
                            PYCODE: {
                                type: Scratch.ArgumentType.STRING,
                                defaultValue: 'Folder.list_items("/")'
                            }
                        }
                    }
                ]
            };
        }

        isWindowAvailable() {
            return !!(window.pywebview && window.pywebview.api);
        }

        async runPython(args) {
            try {
                const result = await window.pywebview.api.pycode(
                    String(args.PYCODE)
                );

                if (result === undefined || result === null) {
                    return '';
                }

                if (typeof result === 'object') {
                    return JSON.stringify(result);
                }

                return String(result);
            } catch (error) {
                return String(error);
            }
        }
    }

    Scratch.extensions.register(new aysWindow());
})(Scratch);